# NutriMatrix-Engine

NutriMatrix-Engine is an AI-inspired nutritional analysis sandbox that turns
unstructured meal descriptions into a structured macro and chemical profile.
It uses a local heuristic food database to identify known ingredients,
accounts for simple quantity modifiers, detects threshold violations, and
calculates corrective macro recommendations.

## Architecture

- `ingredient_agent.py`: parses meal intent and builds a nutritional profile.
- `macro_optimizer.py`: evaluates the profile against daily target vectors.
- `main.py`: runs the end-to-end analysis and reports processing latency.
- `.github/workflows/macro-analysis.yml`: executes the analysis in CI.

## Run locally

Requires Python 3.11 or newer. No third-party packages are needed.

```bash
python main.py
```

The included simulation analyzes a double cheeseburger, bacon, a large side
of fries, and cola. The engine reports calories, protein, fat, sugar, sodium,
health alerts, and a protein-focused corrective action plan.

## Scope

This project is an educational heuristic demonstration, not medical advice.
Food values are mock estimates and should not replace a verified nutrition
label or guidance from a qualified health professional.