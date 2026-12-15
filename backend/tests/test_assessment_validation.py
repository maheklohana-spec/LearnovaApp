import pytest

from assessment_engine import ASSESSMENT_CONFIG, validate_assessment


def make_questions(config):
    return [
        {"subject": subject, "difficulty": level, "question": "Sample question?",
         "options": ["A", "B", "C", "D"], "correctAnswer": 0}
        for subject, details in config.items()
        for level in ("beginner", "intermediate", "advanced")
        for _ in range(details[level])
    ]


@pytest.mark.parametrize("standard", ["10", "12"])
def test_valid_distribution(standard):
    config = ASSESSMENT_CONFIG[standard]
    assert validate_assessment(make_questions(config), config)


@pytest.mark.parametrize("field,value", [
    ("correctAnswer", True), ("correctAnswer", 4), ("correctAnswer", "0"),
    ("question", " "), ("question", 123), ("options", ["A", "B", "C"]),
    ("options", ["A", "a", "B", "C"]), ("options", ["A", "", "C", "D"]),
    ("subject", []), ("subject", "Unknown"), ("difficulty", "expert"),
])
def test_rejects_invalid_question(field, value):
    config = ASSESSMENT_CONFIG["10"]
    questions = make_questions(config)
    questions[0][field] = value
    assert not validate_assessment(questions, config)


def test_rejects_wrong_distribution():
    config = ASSESSMENT_CONFIG["10"]
    questions = make_questions(config)
    questions[0]["difficulty"] = "advanced"
    assert not validate_assessment(questions, config)


@pytest.mark.parametrize("value", [None, {}, [], [None] * 15])
def test_rejects_malformed_questions(value):
    assert not validate_assessment(value, ASSESSMENT_CONFIG["10"])
