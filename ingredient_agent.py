import re


class IngredientAgent:
    """Extract known foods and estimate their nutritional contribution."""

    def __init__(self):
        self.food_db = {
            "cheeseburger": {
                "calories": 535,
                "protein": 30,
                "fat": 28,
                "sugar": 6,
                "sodium": 1050,
            },
            "bacon": {
                "calories": 43,
                "protein": 3,
                "fat": 3.3,
                "sugar": 0,
                "sodium": 137,
            },
            "fries": {
                "calories": 365,
                "protein": 4,
                "fat": 17,
                "sugar": 0.3,
                "sodium": 240,
            },
            "cola": {
                "calories": 150,
                "protein": 0,
                "fat": 0,
                "sugar": 39,
                "sodium": 45,
            },
        }

    def parse_meal_intent(self, raw_input_text: str) -> dict:
        """Process an unstructured meal phrase into atomic nutrition totals."""
        print(
            f'🕵️‍♂️ [IngredientAgent] Analyzing food payload: "{raw_input_text}"'
        )

        totals = {macro: 0 for macro in next(iter(self.food_db.values()))}
        cleaned_text = raw_input_text.lower()

        for item, macros in self.food_db.items():
            if not re.search(rf"\b{re.escape(item)}\b", cleaned_text):
                continue

            multiplier = 1
            if "double" in cleaned_text and item == "cheeseburger":
                multiplier = 2
            if "large" in cleaned_text and item == "fries":
                multiplier = 1.5

            for macro in totals:
                totals[macro] += round(macros[macro] * multiplier, 2)

        return totals