from flask import Blueprint

approvals_bp = Blueprint("approvals", __name__, url_prefix="/admin/approvals")

@approvals_bp.route("/")
def approvals():
    return "Approvals coming soon"
