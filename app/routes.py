from flask import Blueprint, render_template, request, redirect, url_for, flash
from .db import get_db

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    category = request.args.get("category", "").strip()
    search = request.args.get("q", "").strip()

    query = "SELECT * FROM products WHERE 1=1"
    params = []

    if category:
        query += " AND category = ?"
        params.append(category)

    if search:
        query += " AND (name LIKE ? OR description LIKE ?)"
        params.extend([f"%{search}%", f"%{search}%"])

    query += " ORDER BY created_at DESC"

    conn = get_db()
    products = conn.execute(query, params).fetchall()
    categories = [
        row["category"]
        for row in conn.execute("SELECT DISTINCT category FROM products ORDER BY category").fetchall()
    ]

    return render_template(
        "index.html",
        products=products,
        categories=categories,
        selected_category=category,
        search=search,
    )


@main_bp.route("/inquiry", methods=["GET", "POST"])
def inquiry():
    conn = get_db()
    products = conn.execute("SELECT id, name FROM products ORDER BY name").fetchall()

    if request.method == "POST":
        customer_name = request.form.get("customer_name", "").strip()
        contact = request.form.get("phone_or_email", "").strip()
        product_id = request.form.get("product_id") or None
        raw_qty = request.form.get("quantity", "1").strip()
        notes = request.form.get("notes", "").strip()

        try:
            quantity = max(1, int(raw_qty))
        except ValueError:
            quantity = 1

        if not customer_name or not contact:
            flash("Please enter both your name and phone/email.", "error")
            return render_template("inquiry.html", products=products)

        conn.execute(
            """
            INSERT INTO inquiries (customer_name, phone_or_email, product_id, quantity, notes)
            VALUES (?, ?, ?, ?, ?)
            """,
            (customer_name, contact, product_id, quantity, notes),
        )
        conn.commit()
        flash("Inquiry submitted.", "success")
        return redirect(url_for("main.index"))

    return render_template("inquiry.html", products=products)
