import pytest

from src.score_utils import calculate_final_score, is_eligible_for_reward


@pytest.mark.parametrize(
    "base_score,bonus_pct,penalty,expected",
    [
        (80, 25, 5, 95.0),       # standard positive case
        (100, 0, 0, 100.0),      # no bonus / no penalty
        (81, 17.5, 3.2, 91.98),  # decimal inputs with rounding
    ],
)
def test_calculate_final_score_positive_cases(base_score, bonus_pct, penalty, expected):
    result = calculate_final_score(base_score=base_score, bonus_pct=bonus_pct, penalty=penalty)
    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "base_score,bonus_pct,penalty,expected",
    [
        (-50, 10, 5, -60.0),      # negative base score
        (100, -20, 0, 80.0),      # negative bonus (acts as reduction)
        (100, 10, -5, 115.0),     # negative penalty (acts as extra addition)
        (-10, -10, -5, -4.0),     # all negative inputs
    ],
)
def test_calculate_final_score_negative_value_cases(base_score, bonus_pct, penalty, expected):
    result = calculate_final_score(base_score=base_score, bonus_pct=bonus_pct, penalty=penalty)
    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "base_score,bonus_pct,penalty",
    [
        ("80", 10, 5),
        (80, "10", 5),
        (80, 10, "5"),
    ],
)
def test_calculate_final_score_raises_type_error_for_non_numeric_inputs(base_score, bonus_pct, penalty):
    with pytest.raises(TypeError):
        calculate_final_score(base_score=base_score, bonus_pct=bonus_pct, penalty=penalty)


def test_is_eligible_for_reward_defaults_threshold():
    assert is_eligible_for_reward(score=75.0)


def test_is_eligible_for_reward_fails_when_score_is_lower():
    assert not is_eligible_for_reward(score=74.999)
