from flask import Blueprint, render_template, request, redirect, url_for, flash
from .db import get_db

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")
ALLOWED_STATUSES = ("New", "Contacted", "Confirmed", "Dispatched")


@admin_bp.route("/")
def dashboard():
    conn = get_db()
    dm_orders = conn.execute(
        "SELECT o.id, o.buyer_handle, o.channel, o.quantity, o.notes, o.status, o.created_at, "
        "s.sku, s.title, v.color_name "
        "FROM dm_orders o "
        "JOIN sarees s ON s.id = o.saree_id "
        "LEFT JOIN saree_variants v ON v.id = o.variant_id "
        "ORDER BY o.created_at DESC, o.id DESC"
    ).fetchall()

    inquiries = conn.execute(
        "SELECT i.id, i.customer_name, i.phone_or_email, i.quantity, i.notes, i.status, i.created_at, "
        "p.name AS product_name "
        "FROM inquiries i "
        "LEFT JOIN products p ON p.id = i.product_id "
        "ORDER BY i.created_at DESC, i.id DESC"
    ).fetchall()

    return render_template(
        "admin.html",
        dm_orders=dm_orders,
        inquiries=inquiries,
        statuses=ALLOWED_STATUSES,
    )


@admin_bp.route("/orders/<int:order_id>/status", methods=["POST"])
def update_dm_order_status(order_id):
    status = request.form.get("status", "").strip()
    if status not in ALLOWED_STATUSES:
        flash("Invalid order status.", "error")
        return redirect(url_for("admin.dashboard"))

    conn = get_db()
    cur = conn.execute("UPDATE dm_orders SET status = ? WHERE id = ?", (status, order_id))
    conn.commit()
    flash("DM order updated." if cur.rowcount else "DM order not found.", "success" if cur.rowcount else "error")
    return redirect(url_for("admin.dashboard"))


@admin_bp.route("/inquiries/<int:inquiry_id>/status", methods=["POST"])
def update_inquiry_status(inquiry_id):
    status = request.form.get("status", "").strip()
    if status not in ALLOWED_STATUSES:
        flash("Invalid inquiry status.", "error")
        return redirect(url_for("admin.dashboard"))

    conn = get_db()
    cur = conn.execute("UPDATE inquiries SET status = ? WHERE id = ?", (status, inquiry_id))
    conn.commit()
    flash("Inquiry updated." if cur.rowcount else "Inquiry not found.", "success" if cur.rowcount else "error")
    return redirect(url_for("admin.dashboard"))
