import pytest

from test_series.evaluation import evaluate_mcq
from test_series.performance import calculate_new_level
from test_series.utils import calculate_time_limit, normalize_level


@pytest.mark.parametrize("answer,correct,unanswered,marks", [
    (0, True, False, 1), ("0", True, False, 1), (1, False, False, 0),
    (None, False, True, 0), ("", False, True, 0), ("bad", False, False, 0),
])
def test_mcq(answer, correct, unanswered, marks):
    assert evaluate_mcq({"correctAnswer": 0}, answer) == {
        "isCorrect": correct, "isUnanswered": unanswered, "obtainedMarks": marks,
    }


@pytest.mark.parametrize("level,scores,expected", [
    ("beginner", [], "beginner"),
    ("beginner", [100], "beginner"),
    ("beginner", [75, 75], "intermediate"),
    ("intermediate", [80, 80], "advanced"),
    ("intermediate", [39, 39, 39], "beginner"),
    ("intermediate", [40, 40, 40], "intermediate"),
    ("advanced", [20, 20], "advanced"),
    ("advanced", [39, 39, 39], "intermediate"),
    ("advanced", [90, 90, 90], "advanced"),
])
def test_adaptive_levels(level, scores, expected):
    assert calculate_new_level(level, scores) == expected


@pytest.mark.parametrize("value,expected", [
    (" Advanced ", "advanced"), ("invalid", "beginner"), ("", "beginner"),
])
def test_normalization(value, expected):
    assert normalize_level(value) == expected


def test_time_limits():
    assert calculate_time_limit("Mathematics", 10) == 20
    assert calculate_time_limit("Science", 10) == 60
