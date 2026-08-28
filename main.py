import time

from ingredient_agent import IngredientAgent
from macro_optimizer import MacroOptimizer


def run_nutrition_simulation():
    print("========================================================")
    print(" NutriMatrix Engine Core Operational [Platform: Python] ")
    print("========================================================\n")

    agent = IngredientAgent()
    optimizer = MacroOptimizer()
    meal_log = (
        "Had a double cheeseburger with extra bacon, a large side of fries, "
        "and a cola"
    )

    start_time = time.perf_counter_ns()
    extracted_macros = agent.parse_meal_intent(meal_log)
    optimization_report = optimizer.evaluate_and_optimize(extracted_macros)
    end_time = time.perf_counter_ns()
    latency_ms = (end_time - start_time) / 1_000_000.0

    print("\n📦 NUTRITIONAL PROFILE SUMMARY METRICS:")
    for macro, value in extracted_macros.items():
        unit = "mg" if macro == "sodium" else "g" if macro != "calories" else "kcal"
        print(f" 🔹 {macro.capitalize()}: {value} {unit}")

    print("\n💡 AGENT ARCHITECTURE RECOMMENDATIONS:")
    print(f" 🛠️ Action Plan: {optimization_report['suggested_remedy']}")
    print(f"⏱️ Optimization Latency: {latency_ms:.3f} ms\n")


if __name__ == "__main__":
    run_nutrition_simulation()