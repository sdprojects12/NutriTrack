# NutriTrack Recipe Nutrition Audit

**Audit scope:** read-only review of the 50 recipe tuples in `scripts/reference_data.py`. No application code, recipe values, migration/schema, or SQLite database was changed or accessed. External nutrition data was not queried; source names below are verification targets, not evidence of a match.

## Executive summary

The catalogue contains exactly 50 uniquely named records. All 50 include a name, description, ingredient string, instructions, meal type, dietary classification, allergen-tag field, and positive numeric calories/protein/carbohydrate/fat values. No record exceeded the requested 15% macro-energy discrepancy screen. The largest absolute difference is Vegetable Pulao with Raita: 421.1 kcal from the 4/4/9 macro calculation versus 460 stored kcal (8.5%).

This is a **screening check**, not definitive nutritional validation. The source has no structured ingredient quantities, recipe yield, serving count, or serving weights, so recipe totals and per-serving interpretation cannot be independently reconstructed. No recipe is classified as externally verified in this audit.

### Evidence labels

- **Verified catalogue facts:** counts, duplicate-name check, field presence/types, stored text and stored macro values as present in the source file.
- **Calculated estimate:** macro energy using protein ? 4 + carbohydrate ? 4 + fat ? 9, from the stored macros only.
- **Unresolved:** actual nutrition, serving basis, exact allergens, ingredient amounts, yield, preparation state, and whether the estimates describe one serving. Text-based ingredient/tag checks are review flags, not definitive allergen determinations.

## Catalogue integrity

| Check | Result |
|---|---:|
| Recipe records | 50 |
| Unique names | 50 (0 duplicate names) |
| Missing name/description/ingredients/instructions | 0 |
| Missing or invalid positive macro values | 0 |
| Missing meal type or dietary classification | 0 |
| Records over 15% macro-energy difference | 0 |
| Structured ingredient amounts / yield / serving weight | Absent for all 50 |

The allergen field is populated as an empty string for some recipes; the CSV labels those as ?None listed,? which does **not** mean allergen-free. A compact text scan found the following likely tag/classification inconsistencies or recipe-completeness flags. They require human review against intended recipe formulations:

| Recipe | Review flag |
|---|---|
| Vegetable Poha | Mustard seeds present; Mustard tag absent. |
| Masala Dosa | Mustard seeds present; Mustard tag absent. Chutney and sambar named as served components but absent from ingredient list. |
| Paneer Butter Masala with Roti | Cashew present; Tree Nuts tag absent. |
| Roasted Makhana | ?Ghee or oil? conflicts with Vegan classification for ghee version; Dairy tag absent for ghee version. |
| Dal Tadka with Chapati | Ghee present conflicts with Vegan classification; Dairy tag absent. |
| Kadhi Pakora with Rice | Name includes pakora, but ingredient list and method describe kadhi and rice only. |
| Dhokla with Green Chutney | Name includes green chutney, but chutney components/method are absent. |
| Besan Chilla with Mint Chutney | Chutney is mentioned, but only mint and lemon appear in ingredients; component quantities/method are not specified. |
| Ragi Dosa | Tomato chutney named as serving component; ingredient list gives tomato but no complete chutney specification. |

This scan does not determine cross-contact risks or allergens in unspecified compound ingredients such as spice blends, batter, biscuits, bread, or packaged products. ?Vegan?/?Vegetarian?/?Eggetarian?/?Non-Vegetarian? classifications were reviewed for obvious textual conflict only; they are not independently certified. In particular, absence of an obvious mismatch is not proof of consistency.

## Macro plausibility screening

Formula: **macro energy (kcal) = protein (g) ? 4 + carbohydrate (g) ? 4 + fat (g) ? 9**. Difference shown is calculated macro energy minus stored calories; percentage is absolute difference divided by stored calories. Records above 15% would be flagged for manual review. None crossed that threshold. Values can differ because of rounding, fiber and other energy contributions, food-specific factors, recipe composition, and an unknown serving basis. This arithmetic cannot establish nutrient accuracy.

### All 50 stored records

| # | Recipe | Meal | Dietary classification | Ingredient list (as stored) | Allergen tags (as stored) | kcal | Protein g | Carbs g | Fat g | 4/4/9 kcal | ? % |
|---:|---|---|---|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Vegetable Poha | Breakfast | Vegan | Poha (flattened rice), onion, green chilli, curry leaves, mustard seeds, turmeric, peanuts, lemon, coriander | Peanut | 250 | 4.5 | 42.0 | 7.0 | 249.0 | 0.4% |
| 2 | Masala Dosa | Breakfast | Vegan | Dosa batter (rice, urad dal), potato, onion, mustard seeds, turmeric, curry leaves, oil | None listed (not an allergen-free claim) | 350 | 6.5 | 55.0 | 12.0 | 354.0 | 1.1% |
| 3 | Sprouted Moong Salad | Breakfast | Vegan | Sprouted moong beans, onion, tomato, lemon, chaat masala, coriander | None listed (not an allergen-free claim) | 150 | 9.0 | 22.0 | 1.5 | 137.5 | 8.3% |
| 4 | Rajma Chawal | Lunch | Vegan | Rajma (kidney beans), onion, tomato, ginger-garlic, rice, garam masala | None listed (not an allergen-free claim) | 465 | 15.0 | 85.0 | 6.4 | 457.6 | 1.6% |
| 5 | Paneer Butter Masala with Roti | Lunch | Vegetarian | Paneer, tomato, butter, cream, cashew, whole wheat roti | Dairy,Gluten | 480 | 16.5 | 30.0 | 31.5 | 469.5 | 2.2% |
| 6 | Chicken Curry with Rice | Lunch | Non-Vegetarian | Chicken, onion, tomato, ginger-garlic, curry spices, rice | None listed (not an allergen-free claim) | 525 | 30.3 | 53.0 | 20.4 | 516.8 | 1.6% |
| 7 | Sambar Rice | Lunch | Vegan | Toor dal, mixed vegetables, tamarind, sambar powder, rice | None listed (not an allergen-free claim) | 350 | 10.3 | 67.0 | 3.9 | 344.3 | 1.6% |
| 8 | Roasted Makhana | Snack | Vegan | Makhana (fox nuts), ghee or oil, rock salt, spices | None listed (not an allergen-free claim) | 130 | 4.0 | 22.0 | 3.0 | 131.0 | 0.8% |
| 9 | Peanut Chaat | Snack | Vegan | Peanuts, onion, tomato, green chilli, lemon, chaat masala | Peanut | 180 | 7.5 | 15.0 | 10.0 | 180.0 | 0.0% |
| 10 | Curd with Fruit | Snack | Vegetarian | Curd (yogurt), seasonal fruit, honey (optional) | Dairy | 160 | 7.5 | 20.0 | 6.3 | 166.7 | 4.2% |
| 11 | Masala Chai with Biscuits | Snack | Vegetarian | Tea leaves, milk, ginger, cardamom, sugar, digestive biscuits | Dairy,Gluten | 220 | 4.5 | 30.0 | 8.5 | 214.5 | 2.5% |
| 12 | Dal Tadka with Chapati | Dinner | Vegan | Toor/moong dal, cumin, garlic, tomato, ghee, chapati | Gluten | 310 | 15.1 | 53.0 | 3.9 | 307.5 | 0.8% |
| 13 | Palak Paneer with Roti | Dinner | Vegetarian | Spinach, paneer, onion, tomato, ginger-garlic, roti | Dairy,Gluten | 384 | 15.2 | 28.0 | 25.5 | 402.3 | 4.8% |
| 14 | Egg Curry with Rice | Dinner | Eggetarian | Boiled eggs, onion, tomato, ginger-garlic, curry spices, rice | Egg | 465 | 18.3 | 53.6 | 19.4 | 462.2 | 0.6% |
| 15 | Vegetable Pulao with Raita | Dinner | Vegetarian | Rice, mixed vegetables, whole spices, curd, cucumber | Dairy | 460 | 9.9 | 65.0 | 13.5 | 421.1 | 8.5% |
| 16 | Idli with Sambar | Breakfast | Vegan | Idli batter (rice, urad dal), toor dal, tomato, carrot, drumstick, tamarind, sambar powder | None listed (not an allergen-free claim) | 310 | 11.0 | 60.0 | 3.0 | 311.0 | 0.3% |
| 17 | Besan Chilla with Mint Chutney | Breakfast | Vegan | Besan (gram flour), onion, tomato, spinach, green chilli, cumin, mint, lemon | None listed (not an allergen-free claim) | 290 | 13.0 | 42.0 | 8.0 | 292.0 | 0.7% |
| 18 | Vegetable Upma | Breakfast | Vegan | Semolina, peas, carrot, onion, mustard seeds, curry leaves, ginger, lemon | Gluten,Mustard | 320 | 9.0 | 55.0 | 7.0 | 319.0 | 0.3% |
| 19 | Oats Vegetable Dalia | Breakfast | Vegan | Broken wheat, rolled oats, peas, carrot, beans, onion, cumin | Gluten | 330 | 12.0 | 58.0 | 6.0 | 334.0 | 1.2% |
| 20 | Methi Thepla with Curd | Breakfast | Vegetarian | Whole wheat flour, fresh fenugreek leaves, yogurt, turmeric, sesame seeds, curd | Gluten,Dairy,Sesame | 360 | 12.0 | 53.0 | 11.0 | 359.0 | 0.3% |
| 21 | Ragi Dosa | Breakfast | Vegan | Ragi flour, rice flour, urad dal batter, onion, cumin, tomato, curry leaves | None listed (not an allergen-free claim) | 280 | 8.0 | 53.0 | 5.0 | 289.0 | 3.2% |
| 22 | Masala Omelette with Roti | Breakfast | Eggetarian | Eggs, onion, tomato, green chilli, coriander, whole wheat roti | Egg,Gluten | 390 | 22.0 | 35.0 | 16.0 | 372.0 | 4.6% |
| 23 | Chana Masala with Brown Rice | Lunch | Vegan | Chickpeas, onion, tomato, ginger, garlic, chana masala, brown rice | None listed (not an allergen-free claim) | 490 | 19.0 | 82.0 | 9.0 | 485.0 | 1.0% |
| 24 | Kadhi Pakora with Rice | Lunch | Vegetarian | Yogurt, besan (gram flour), onion, cumin, fenugreek seeds, curry leaves, rice | Dairy | 460 | 14.0 | 72.0 | 12.0 | 452.0 | 1.7% |
| 25 | Baingan Bharta with Roti | Lunch | Vegan | Eggplant, tomato, onion, garlic, green chilli, coriander, whole wheat roti | Gluten | 390 | 11.0 | 64.0 | 10.0 | 390.0 | 0.0% |
| 26 | Lemon Rice with Peanuts | Lunch | Vegan | Cooked rice, peanuts, mustard seeds, curry leaves, turmeric, lemon, urad dal | Peanut,Mustard | 410 | 9.0 | 68.0 | 12.0 | 416.0 | 1.5% |
| 27 | Vegetable Khichdi | Lunch | Vegan | Rice, moong dal, peas, carrot, beans, turmeric, cumin, ginger | None listed (not an allergen-free claim) | 390 | 14.0 | 70.0 | 6.0 | 390.0 | 0.0% |
| 28 | Fish Curry with Rice | Lunch | Non-Vegetarian | White fish, tomato, onion, ginger, garlic, tamarind, turmeric, rice | None listed (not an allergen-free claim) | 470 | 30.0 | 58.0 | 12.0 | 460.0 | 2.1% |
| 29 | Chicken Tikka with Salad | Lunch | Non-Vegetarian | Chicken breast, yogurt, ginger-garlic, cumin, paprika, lemon, cucumber, onion | Dairy | 390 | 42.0 | 20.0 | 15.0 | 383.0 | 1.8% |
| 30 | Moong Dal Chilla | Snack | Vegan | Yellow moong dal, ginger, green chilli, cumin, coriander, spinach | None listed (not an allergen-free claim) | 260 | 17.0 | 36.0 | 6.0 | 266.0 | 2.3% |
| 31 | Roasted Chana and Cucumber Chaat | Snack | Vegan | Roasted chana, cucumber, tomato, onion, lemon, chaat masala, coriander | None listed (not an allergen-free claim) | 210 | 11.0 | 34.0 | 4.0 | 216.0 | 2.9% |
| 32 | Bhel Puri | Snack | Vegan | Puffed rice, tomato, onion, boiled potato, coriander, tamarind chutney, green chutney, sev | Gluten | 250 | 6.0 | 48.0 | 5.0 | 261.0 | 4.4% |
| 33 | Corn Sundal | Snack | Vegan | Sweetcorn, chickpeas, mustard seeds, curry leaves, grated coconut, lemon | Mustard | 230 | 10.0 | 39.0 | 5.0 | 241.0 | 4.8% |
| 34 | Dhokla with Green Chutney | Snack | Vegetarian | Besan (gram flour), yogurt, ginger, green chilli, mustard seeds, curry leaves, lemon | Dairy,Mustard | 220 | 10.0 | 34.0 | 5.0 | 221.0 | 0.5% |
| 35 | Sweet Potato Chaat | Snack | Vegan | Sweet potato, lemon, coriander, cumin, chaat masala, green chilli | None listed (not an allergen-free claim) | 190 | 3.0 | 42.0 | 1.0 | 189.0 | 0.5% |
| 36 | Sprouted Moong Bhel | Snack | Vegan | Sprouted moong beans, puffed rice, tomato, onion, cucumber, lemon, coriander | None listed (not an allergen-free claim) | 240 | 13.0 | 42.0 | 2.0 | 238.0 | 0.8% |
| 37 | Masala Corn | Snack | Vegetarian | Sweetcorn, lime, chilli powder, cumin, coriander, butter (optional) | Dairy | 180 | 6.0 | 32.0 | 4.0 | 188.0 | 4.4% |
| 38 | Cucumber Peanut Kosambari | Snack | Vegan | Cucumber, soaked moong dal, peanuts, coconut, lemon, coriander, mustard seeds | Peanut,Mustard | 220 | 11.0 | 25.0 | 9.0 | 225.0 | 2.3% |
| 39 | Masoor Dal with Jeera Rice | Dinner | Vegan | Red lentils, tomato, onion, garlic, cumin, rice, coriander | None listed (not an allergen-free claim) | 440 | 19.0 | 76.0 | 7.0 | 443.0 | 0.7% |
| 40 | Lauki Chana Dal | Dinner | Vegan | Bottle gourd, chana dal, tomato, ginger, cumin, turmeric, coriander | None listed (not an allergen-free claim) | 330 | 16.0 | 57.0 | 5.0 | 337.0 | 2.1% |
| 41 | Aloo Gobi with Chapati | Dinner | Vegan | Potato, cauliflower, tomato, ginger, cumin, turmeric, whole wheat chapati | Gluten | 420 | 11.0 | 72.0 | 10.0 | 422.0 | 0.5% |
| 42 | Tofu Palak with Brown Rice | Dinner | Vegan | Tofu, spinach, onion, tomato, ginger, garlic, brown rice | Soy | 430 | 25.0 | 57.0 | 12.0 | 436.0 | 1.4% |
| 43 | Vegetable Jalfrezi with Roti | Dinner | Vegan | Bell pepper, carrot, beans, peas, tomato, onion, whole wheat roti | Gluten | 400 | 12.0 | 65.0 | 10.0 | 398.0 | 0.5% |
| 44 | Matar Paneer with Jeera Rice | Dinner | Vegetarian | Paneer, green peas, tomato, onion, ginger, cumin, rice | Dairy | 500 | 22.0 | 66.0 | 17.0 | 505.0 | 1.0% |
| 45 | Tandoori Chicken with Cucumber Salad | Dinner | Non-Vegetarian | Chicken, yogurt, lemon, ginger-garlic, tandoori masala, cucumber, onion | Dairy | 420 | 44.0 | 18.0 | 18.0 | 410.0 | 2.4% |
| 46 | Keema Matar with Roti | Dinner | Non-Vegetarian | Lean chicken mince, peas, tomato, onion, ginger, garlic, whole wheat roti | Gluten | 470 | 36.0 | 48.0 | 14.0 | 462.0 | 1.7% |
| 47 | Egg Bhurji with Whole Wheat Toast | Dinner | Eggetarian | Eggs, tomato, onion, green chilli, coriander, whole wheat bread | Egg,Gluten | 360 | 23.0 | 33.0 | 14.0 | 350.0 | 2.8% |
| 48 | Prawn Coconut Curry with Rice | Dinner | Non-Vegetarian | Prawns, light coconut milk, tomato, onion, ginger, garlic, rice | Shellfish | 480 | 29.0 | 62.0 | 12.0 | 472.0 | 1.7% |
| 49 | Chicken Saag with Millet Roti | Dinner | Non-Vegetarian | Chicken, spinach, onion, tomato, ginger, garlic, millet flour | None listed (not an allergen-free claim) | 430 | 39.0 | 43.0 | 11.0 | 427.0 | 0.7% |
| 50 | Vegetable Dal Soup | Dinner | Vegan | Moong dal, carrot, tomato, onion, cumin, turmeric, coriander | None listed (not an allergen-free claim) | 300 | 16.0 | 48.0 | 5.0 | 301.0 | 0.3% |

The CSV contains the full description and instructions in addition to every field in this table, calculated signed difference, flags, serving notes, priority, and source lookup terms.

## Serving consistency, completeness, and optional ingredients

All 50 records lack structured ingredient quantities and serving weights; the tuple also lacks an explicit yield or serving count. Therefore no serving count is inferred. Descriptions and methods often imply plated meals or multi-part servings (for example, curry with rice/roti, dosa with chutney/sambar, raita, salads, toast, or biscuits), but the relative amounts are unknown. The stored macro values cannot be tied to component amounts from the catalogue.

Material optional/variable items identified in the text:

- **Roasted Makhana:** ?ghee or oil? changes dairy status and fat contribution; amount is unspecified.
- **Curd with Fruit:** optional honey; amount is unspecified.
- **Masala Corn:** optional butter; amount is unspecified.
- **Vegetable Khichdi:** optional light tempering in instructions; fat, type, and amount are unspecified and not listed among ingredients.
- **Dal Tadka with Chapati:** ghee is listed but amount is unspecified.

Other methods mention oil, greasing, tempering, or seasoning without amounts; ingredient lists do not consistently enumerate cooking fat, salt, water, or compound components. These omissions block reproducible nutrient calculations. The named-component flags in the integrity table also mean a full plate may not be represented by the listed ingredient string.

## External verification plan and priorities

No exact INDB recipe match, USDA FoodData Central (FDC) record, nutrient value, or FDC ID was checked for these 50 records. The CSV provides the exact local recipe name as an **INDB search candidate** and ingredient-derived **FDC component search terms**, not matched records. A matching generic ingredient is not validation of a composite recipe. For a defensible recalculation, first obtain and document the intended ingredient amounts, cooked/raw state, edible yield, and portions; then match each component to an appropriate source record and sum the components with documented assumptions.

Priority is for review order, not a claim that other recipes are accurate:

- **P1 ? resolve formulation and safety metadata first:** Vegetable Poha; Masala Dosa; Paneer Butter Masala with Roti; Roasted Makhana; Dal Tadka with Chapati; Kadhi Pakora with Rice; Dhokla with Green Chutney; Besan Chilla with Mint Chutney; Ragi Dosa. These have likely allergen/diet-tag issues, missing named components, or materially variable ingredients.
- **P2 ? verify composite meals and higher-complexity plates:** other rice/roti meals, dairy/egg/meat/seafood dishes, and plates with sides. The CSV assigns P2 to these by name; priority remains a triage estimate.
- **P3 ? verify remaining simpler snacks, salads, and single-dish recipes.** Even these require quantities, yield, preparation state, and source mapping before their calorie/macro figures can be called verified.

### Source fit and licensing

The Anuvaad INDB is described as an open-access database of standard Indian recipes. Its published methodology says the workbook includes ingredient amounts, total weight, servings and serving size, with nutrient calculations primarily based on IFCT 2017/2004 and supplementary UK food-composition and USDA data ([INDB overview](https://www.anuvaad.org.in/indian-diet-data/), [methodology](https://www.anuvaad.org.in/methodology/)). These make INDB a strong candidate for exact Indian dish comparisons, but no matching recipe was confirmed here. Before redistributing any INDB-derived records or values, confirm the license terms for the actual workbook/data asset; the CC-BY license of an associated manuscript should not be assumed to license the underlying dataset.

USDA FoodData Central is suitable for component-food checks where the food/preparation state is represented. Its official API guide states FDC data are public domain under CC0 1.0 and requests attribution ([FoodData Central API guide](https://fdc.nal.usda.gov/api-guide/)). FDC component values alone cannot verify an Indian mixed dish or serving size. No API calls were made in this audit.

## Remaining unresolved assumptions

The catalogue does not state whether the macros refer to the whole listed preparation or a portion, how many portions it yields, raw/cooked weights, edible portions, brands, exact recipes for compound ingredients, cooking oil absorption, or whether side dishes are included. These are unresolved, not assumed. The current figures should be treated as unverified estimates until the recipe basis and source calculations are documented.
