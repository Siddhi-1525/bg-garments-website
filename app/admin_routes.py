from flask import Blueprint, render_template
from .db import get_db

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

@admin_bp.route("/")
def dashboard():
    conn = get_db()
    dm_orders = conn.execute(
        "SELECT o.id, o.buyer_handle, o.channel, o.quantity, o.notes, o.created_at, "
        "s.sku, s.title, v.color_name "
        "FROM dm_orders o "
        "JOIN sarees s ON s.id = o.saree_id "
        "LEFT JOIN saree_variants v ON v.id = o.variant_id "
        "ORDER BY o.created_at DESC, o.id DESC"
    ).fetchall()
    inquiries = conn.execute(
        "SELECT i.id, i.customer_name, i.phone_or_email, i.quantity, i.notes, i.created_at, "
        "p.name AS product_name "
        "FROM inquiries i "
        "LEFT JOIN products p ON p.id = i.product_id "
        "ORDER BY i.created_at DESC, i.id DESC"
    ).fetchall()
    return render_template("admin.html", dm_orders=dm_orders, inquiries=inquiries)
