"""Insert or refresh the curated local recipe catalog."""

from scripts.reference_data import ALLERGIES, RECIPES

# Explicit allowlist: adding a future recipe does not silently mark its
# allergen metadata reviewed. Review means the listed ingredients and tags
# were checked; it is not a guarantee about compound ingredients or contact.
REVIEWED_RECIPE_NAMES = frozenset({
    "Vegetable Poha", "Masala Dosa", "Sprouted Moong Salad", "Rajma Chawal",
    "Paneer Butter Masala with Roti", "Chicken Curry with Rice", "Sambar Rice",
    "Roasted Makhana", "Peanut Chaat", "Curd with Fruit", "Masala Chai with Biscuits",
    "Dal Tadka with Chapati", "Palak Paneer with Roti", "Egg Curry with Rice",
    "Vegetable Pulao with Raita", "Idli with Sambar", "Besan Chilla with Mint Chutney",
    "Vegetable Upma", "Oats Vegetable Dalia", "Methi Thepla with Curd", "Ragi Dosa",
    "Masala Omelette with Roti", "Chana Masala with Brown Rice", "Kadhi with Rice",
    "Baingan Bharta with Roti", "Lemon Rice with Peanuts", "Vegetable Khichdi",
    "Fish Curry with Rice", "Chicken Tikka with Salad", "Moong Dal Chilla",
    "Roasted Chana and Cucumber Chaat", "Bhel Puri", "Corn Sundal", "Dhokla",
    "Sweet Potato Chaat", "Sprouted Moong Bhel", "Masala Corn",
    "Cucumber Peanut Kosambari", "Masoor Dal with Jeera Rice", "Lauki Chana Dal",
    "Aloo Gobi with Chapati", "Tofu Palak with Brown Rice", "Vegetable Jalfrezi with Roti",
    "Matar Paneer with Jeera Rice", "Tandoori Chicken with Cucumber Salad",
    "Keema Matar with Roti", "Egg Bhurji with Whole Wheat Toast",
    "Prawn Coconut Curry with Rice", "Chicken Saag with Millet Roti", "Vegetable Dal Soup",
})


def seed_recipe_catalog(connection):
    """Upsert curated recipe content and explicit allergen tags by name."""
    for allergen in ALLERGIES:
        connection.execute("INSERT OR IGNORE INTO allergens(name) VALUES (?)", (allergen,))

    # Keep existing database rows and their relationships when correcting a
    # recipe title; otherwise the upsert below would create a 51st/52nd row.
    for old_name, new_name in (
        ("Kadhi Pakora with Rice", "Kadhi with Rice"),
        ("Dhokla with Green Chutney", "Dhokla"),
    ):
        old = connection.execute("SELECT id FROM recipes WHERE name=?", (old_name,)).fetchone()
        current = connection.execute("SELECT id FROM recipes WHERE name=?", (new_name,)).fetchone()
        if old and not current:
            connection.execute("UPDATE recipes SET name=? WHERE id=?", (new_name, old[0]))

    for record in RECIPES:
        (
            name, description, ingredients, instructions, meal_type, diet,
            allergen_names, calories, protein, carbs, fat,
        ) = record
        recipe_id = connection.execute(
            "SELECT id FROM recipes WHERE name = ? ORDER BY id LIMIT 1", (name,),
        ).fetchone()
        values = (description, instructions, meal_type, diet)
        if recipe_id:
            recipe_id = recipe_id[0]
            connection.execute(
                """UPDATE recipes
                   SET description=?, instructions=?, meal_type=?, dietary_type=?
                   WHERE id=?""",
                (*values, recipe_id),
            )
        else:
            cursor = connection.execute(
                """INSERT INTO recipes
                   (name, description, instructions, meal_type, dietary_type)
                   VALUES (?, ?, ?, ?, ?)""",
                (name, *values),
            )
            recipe_id = cursor.lastrowid

        connection.execute(
            """INSERT INTO recipe_catalog
               (recipe_id, ingredients, calories, protein_g, carbohydrates_g, fat_g)
               VALUES (?, ?, ?, ?, ?, ?)
               ON CONFLICT(recipe_id) DO UPDATE SET
                   ingredients=excluded.ingredients, calories=excluded.calories,
                   protein_g=excluded.protein_g,
                   carbohydrates_g=excluded.carbohydrates_g, fat_g=excluded.fat_g""",
            (recipe_id, ingredients, calories, protein, carbs, fat),
        )

        connection.execute(
            """INSERT INTO recipe_allergen_review(recipe_id, reviewed) VALUES (?, ?)
               ON CONFLICT(recipe_id) DO UPDATE SET reviewed=excluded.reviewed""",
            (recipe_id, int(name in REVIEWED_RECIPE_NAMES)),
        )

        connection.execute("DELETE FROM recipe_allergens WHERE recipe_id=?", (recipe_id,))
        for allergen in filter(None, (name.strip() for name in allergen_names.split(","))):
            allergen_id = connection.execute(
                "SELECT id FROM allergens WHERE name=?", (allergen,),
            ).fetchone()
            if allergen_id:
                connection.execute(
                    "INSERT INTO recipe_allergens(recipe_id, allergen_id) VALUES (?, ?)",
                    (recipe_id, allergen_id[0]),
                )
