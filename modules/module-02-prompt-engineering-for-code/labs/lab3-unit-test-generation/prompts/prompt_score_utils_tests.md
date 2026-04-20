# Prompt: Generate pytest module for `score_utils.py`

```text
You are a pytest expert. Inspect the following module and generate one complete test module for it.

Target module: `src/score_utils.py`

Code under test:
"""
def calculate_final_score(base_score: float, bonus_pct: float, penalty: float) -> float:
    bonus_amount = base_score * bonus_pct / 100
    final = base_score + bonus_amount - penalty
    return round(final, 2)

def is_eligible_for_reward(score: float, threshold: float = 75.0) -> bool:
    return score >= threshold
"""

Behavior to assert:
- `calculate_final_score` happy path: bonus and penalty are applied correctly.
- `calculate_final_score` rounds to 2 decimals.
- `calculate_final_score` with zero bonus and zero penalty returns base score.
- `calculate_final_score` with negative values (negative base, bonus, or penalty) computes correctly.
- `calculate_final_score` with non-numeric inputs raises `TypeError`.
- `is_eligible_for_reward` returns True when score equals default threshold.
- `is_eligible_for_reward` returns False when score is just below threshold.
- `is_eligible_for_reward` respects a custom threshold argument.

Constraints:
- Output valid Python using `pytest`.
- Use `pytest.approx` for float assertions where rounding precision could matter.
- Keep tests independent and deterministic.
- Use parameterized tests where appropriate.
- Import only what is needed.
- Return only the final test module code (no explanation text).
```

