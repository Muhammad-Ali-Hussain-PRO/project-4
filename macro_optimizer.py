class MacroOptimizer:
    """Evaluate a meal against active-adult daily nutrition targets."""

    def __init__(self):
        self.daily_targets = {
            "calories": 2200,
            "protein": 140,
            "fat": 70,
            "sugar": 35,
        }

    def evaluate_and_optimize(self, active_macros: dict) -> dict:
        """Flag threshold violations and calculate the protein delta."""
        print(
            "📊 [MacroOptimizer] Evaluating chemical properties against target vectors..."
        )

        if active_macros["sugar"] > self.daily_targets["sugar"]:
            excess_sugar = round(
                active_macros["sugar"] - self.daily_targets["sugar"], 2
            )
            print(
                f"🚨 [CRITICAL ALERT] Glycemic Spike Detected! Sugar intake "
                f"({active_macros['sugar']}g) exceeds recommended limits by "
                f"{excess_sugar}g!"
            )
        if active_macros["sodium"] > 1500:
            print(
                f"⚠️ [WARNING] High Sodium Density ({active_macros['sodium']}mg). "
                "Track hydration parameters closely."
            )

        protein_delta = self.daily_targets["protein"] - active_macros["protein"]
        recommendations = {}
        if protein_delta > 0:
            recommendations["protein_booster_needed_g"] = round(protein_delta, 2)
            recommendations["suggested_remedy"] = (
                "Incorporate 200g of grilled chicken breast or 2 scoops of whey "
                "isolate to hit the daily protein target vector."
            )
        else:
            recommendations["suggested_remedy"] = (
                "Daily protein benchmarks satisfied. Keep current distribution "
                "thresholds steady."
            )

        return recommendations