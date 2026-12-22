from flask import Blueprint, render_template, request, redirect, url_for
from .db import get_db

bg_bp = Blueprint('bgcreation', __name__, url_prefix='/bgcreation')


@bg_bp.route('/launch/<sku>')
def launch_page(sku):
    conn = get_db()
    saree = conn.execute('SELECT * FROM sarees WHERE sku = ? AND is_active = 1', (sku,)).fetchone()
    if not saree:
        return 'Launch not found', 404
    posters = conn.execute('SELECT asset_role, aspect_ratio, file_path, carousel_order, caption_overlay FROM poster_assets WHERE saree_id = ? ORDER BY carousel_order ASC', (saree['id'],)).fetchall()
    variants = conn.execute('SELECT id, color_name, swatch_hex, stock_qty, status FROM saree_variants WHERE saree_id = ? ORDER BY id ASC', (saree['id'],)).fetchall()
    return render_template('bgcreation_launch.html', saree=saree, posters=posters, variants=variants)


@bg_bp.route('/order', methods=['POST'])
def log_dm_order():
    saree_id = int(request.form['saree_id'])
    variant_id = request.form.get('variant_id') or None
    buyer_handle = request.form['buyer_handle'].strip()
    channel = request.form.get('channel', 'DM').strip()
    quantity = max(1, int(request.form.get('quantity', 1)))
    notes = request.form.get('notes', '').strip()
    conn = get_db()
    conn.execute('INSERT INTO dm_orders (saree_id, variant_id, buyer_handle, channel, quantity, notes) VALUES (?, ?, ?, ?, ?, ?)', (saree_id, variant_id, buyer_handle, channel, quantity, notes))
    conn.commit()
    return redirect(url_for('bgcreation.launch_page', sku='BGC-GHICHA-01'))
