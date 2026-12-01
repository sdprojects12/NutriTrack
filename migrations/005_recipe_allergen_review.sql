-- Track whether curated ingredient text and explicit allergen tags received
-- a catalogue review. This is not a safety certification.
CREATE TABLE IF NOT EXISTS recipe_allergen_review (
    recipe_id INTEGER PRIMARY KEY,
    reviewed INTEGER NOT NULL DEFAULT 0 CHECK (reviewed IN (0, 1)),
    FOREIGN KEY (recipe_id) REFERENCES recipes(id) ON DELETE CASCADE
);
