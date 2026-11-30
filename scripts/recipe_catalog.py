"""Insert or refresh the curated local recipe catalog."""

from scripts.reference_data import ALLERGIES, RECIPES


def seed_recipe_catalog(connection):
    """Upsert curated recipe content and explicit allergen tags by name."""
    for allergen in ALLERGIES:
        connection.execute("INSERT OR IGNORE INTO allergens(name) VALUES (?)", (allergen,))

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
