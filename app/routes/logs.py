from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required
from ..models.sync_log import SyncLog
from ..models.customer import Customer

logs_bp = Blueprint("logs", __name__)


@logs_bp.route("/logs")
@login_required
def logs():
    return render_template("logs.html")


@logs_bp.route("/customers")
@login_required
def customers():
    return render_template("customers.html")