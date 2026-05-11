from datetime import datetime
from ..extensions import db, scheduler
from ..models.customer import Customer
from ..models.sync_log import SyncLog
from .mock_api import fetch_customers


def run_sync():
    """
    Core sync function. Fetches from mock API, upserts customers,
    and writes a SyncLog entry. Called by both the manual trigger
    and the scheduler.
    """
    app = scheduler.app

    with app.app_context():
        log = SyncLog(started_at=datetime.utcnow())
        db.session.add(log)
        db.session.commit()

        created = 0
        updated = 0

        try:
            records = fetch_customers()

            for record in records:
                existing = Customer.query.filter_by(
                    external_id=record["external_id"]
                ).first()

                if existing:
                    existing.name = record["name"]
                    existing.email = record["email"]
                    existing.phone = record["phone"]
                    existing.status = record["status"]
                    existing.last_order_date = record["last_order_date"]
                    existing.synced_at = datetime.utcnow()
                    updated += 1
                else:
                    new_customer = Customer(
                        external_id=record["external_id"],
                        name=record["name"],
                        email=record["email"],
                        phone=record["phone"],
                        status=record["status"],
                        last_order_date=record["last_order_date"],
                        synced_at=datetime.utcnow(),
                    )
                    db.session.add(new_customer)
                    created += 1

            db.session.commit()

            log.status = "success"
            log.records_created = created
            log.records_updated = updated
            log.completed_at = datetime.utcnow()
            db.session.commit()

        except Exception as e:
            db.session.rollback()
            log.status = "failed"
            log.error_message = str(e)
            log.completed_at = datetime.utcnow()
            db.session.commit()

    return log