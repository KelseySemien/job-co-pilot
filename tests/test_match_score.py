import pytest

from resume_tailor import calculate_match_score


def test_no_keywords_in_job_returns_default_50():
    assert calculate_match_score("Python and SQL", "We need a friendly barista") == 50


def test_default_ignores_resume_contents():
    assert calculate_match_score("", "We need a friendly barista") == 50


def test_partial_overlap():
    job = "Python, SQL, Docker and PyTorch required"
    assert calculate_match_score("I know Python", job) == 25


def test_partial_overlap_truncates_rather_than_rounds():
    job = "Python, SQL and Docker required"
    assert calculate_match_score("Python and SQL", job) == 66


def test_full_overlap():
    job = "Python, SQL and Docker required"
    assert calculate_match_score("Docker, SQL, Python", job) == 100


def test_extra_resume_keywords_do_not_raise_score_above_100():
    assert calculate_match_score("python sql docker pytorch", "python") == 100


def test_no_overlap():
    assert calculate_match_score("Retail experience", "Python and SQL") == 0


def test_case_insensitive():
    assert calculate_match_score("PYTHON, Machine Learning", "python, MACHINE LEARNING") == 100


@pytest.mark.parametrize(
    "resume, job, expected",
    [
        ("", "Python required", 0),
        ("Python", "", 50),
        ("", "", 50),
    ],
)
def test_empty_input(resume, job, expected):
    assert calculate_match_score(resume, job) == expected


# Known bug: keywords are matched as substrings, not whole words.
# strict=True makes these fail loudly once the bug is fixed, so the
# marker gets removed and they become ordinary regression tests.
@pytest.mark.xfail(strict=True, reason="substring matching: 'git' matches 'digital'")
def test_keyword_inside_another_word_in_resume_is_not_a_match():
    assert calculate_match_score("digital photography", "Must know git") == 0


@pytest.mark.xfail(strict=True, reason="substring matching: 'api' matches 'rapid'")
def test_keyword_inside_another_word_in_job_is_not_counted():
    assert calculate_match_score("Retail experience", "A rapid-growth team") == 50
