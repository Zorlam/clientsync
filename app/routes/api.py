from flask import Blueprint, jsonify, request, Response
from flask_login import login_required
from ..services.sync_service import run_sync
from ..models.customer import Customer
from ..models.sync_log import SyncLog
import csv
import io

api_bp = Blueprint("api", __name__, url_prefix="/api")


@api_bp.route("/sync/trigger", methods=["POST"])
@login_required
def trigger_sync():
    log = run_sync()
    return jsonify({
        "status": log.status,
        "records_created": log.records_created,
        "records_updated": log.records_updated,
        "completed_at": log.completed_at.isoformat() if log.completed_at else None,
        "error_message": log.error_message,
    })


@api_bp.route("/sync/status", methods=["GET"])
@login_required
def sync_status():
    last_log = SyncLog.query.order_by(SyncLog.started_at.desc()).first()
    if not last_log:
        return jsonify({"last_sync": None, "status": "never"})
    return jsonify({
        "last_sync": last_log.completed_at.isoformat() if last_log.completed_at else None,
        "status": last_log.status,
    })


@api_bp.route("/stats", methods=["GET"])
@login_required
def stats():
    total_customers = Customer.query.count()
    active_customers = Customer.query.filter_by(status="active").count()
    inactive_customers = Customer.query.filter_by(status="inactive").count()
    pending_customers = Customer.query.filter_by(status="pending").count()
    total_syncs = SyncLog.query.count()
    successful_syncs = SyncLog.query.filter_by(status="success").count()
    last_log = SyncLog.query.order_by(SyncLog.started_at.desc()).first()

    return jsonify({
        "total_customers": total_customers,
        "active_customers": active_customers,
        "inactive_customers": inactive_customers,
        "pending_customers": pending_customers,
        "total_syncs": total_syncs,
        "successful_syncs": successful_syncs,
        "last_sync": last_log.completed_at.isoformat() if last_log and last_log.completed_at else None,
        "last_sync_status": last_log.status if last_log else None,
    })


@api_bp.route("/customers", methods=["GET"])
@login_required
def get_customers():
    search = request.args.get("search", "").strip()
    status = request.args.get("status", "").strip()

    query = Customer.query

    if search:
        query = query.filter(
            Customer.name.ilike(f"%{search}%") |
            Customer.email.ilike(f"%{search}%")
        )

    if status:
        query = query.filter_by(status=status)

    customers = query.order_by(Customer.name.asc()).all()
    return jsonify([c.to_dict() for c in customers])


@api_bp.route("/customers/export", methods=["GET"])
@login_required
def export_customers():
    customers = Customer.query.order_by(Customer.name.asc()).all()

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["ID", "External ID", "Name", "Email", "Phone", "Status", "Last Order Date", "Synced At"])

    for c in customers:
        writer.writerow([
            c.id, c.external_id, c.name, c.email,
            c.phone, c.status, c.last_order_date,
            c.synced_at.strftime("%Y-%m-%d %H:%M:%S") if c.synced_at else ""
        ])

    output.seek(0)
    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=customers.csv"}
    )


@api_bp.route("/sync/logs", methods=["GET"])
@login_required
def sync_logs():
    logs = SyncLog.query.order_by(SyncLog.started_at.desc()).limit(50).all()
    return jsonify([l.to_dict() for l in logs])