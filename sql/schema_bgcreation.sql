CREATE TABLE IF NOT EXISTS sarees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sku TEXT NOT NULL UNIQUE,
    brand_name TEXT NOT NULL DEFAULT 'Bgcreation',
    title TEXT NOT NULL,
    fabric TEXT NOT NULL,
    weave_type TEXT NOT NULL,
    silk_mark_certified INTEGER NOT NULL DEFAULT 1,
    has_matching_tassels INTEGER NOT NULL DEFAULT 1,
    has_running_blouse INTEGER NOT NULL DEFAULT 1,
    price_inr REAL NOT NULL,
    lead_note TEXT,
    is_active INTEGER NOT NULL DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS saree_variants (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    saree_id INTEGER NOT NULL,
    color_name TEXT NOT NULL,
    swatch_hex TEXT,
    stock_qty INTEGER NOT NULL DEFAULT 0,
    status TEXT NOT NULL DEFAULT 'available',
    FOREIGN KEY (saree_id) REFERENCES sarees(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS poster_assets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    saree_id INTEGER NOT NULL,
    asset_role TEXT NOT NULL,
    aspect_ratio TEXT NOT NULL,
    file_path TEXT NOT NULL,
    carousel_order INTEGER NOT NULL DEFAULT 1,
    caption_overlay TEXT,
    FOREIGN KEY (saree_id) REFERENCES sarees(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS dm_orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    saree_id INTEGER NOT NULL,
    variant_id INTEGER,
    buyer_handle TEXT NOT NULL,
    channel TEXT NOT NULL DEFAULT 'DM',
    quantity INTEGER NOT NULL DEFAULT 1,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (saree_id) REFERENCES sarees(id),
    FOREIGN KEY (variant_id) REFERENCES saree_variants(id)
);
