-- Store curated ingredient text and estimated per-serving nutrition alongside
-- the existing local recipe records without changing the core recipe schema.
CREATE TABLE IF NOT EXISTS recipe_catalog (
    recipe_id INTEGER PRIMARY KEY,
    ingredients TEXT NOT NULL,
    calories REAL,
    protein_g REAL,
    carbohydrates_g REAL,
    fat_g REAL,
    FOREIGN KEY (recipe_id) REFERENCES recipes(id) ON DELETE CASCADE
);
