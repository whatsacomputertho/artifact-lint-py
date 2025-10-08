from lint.result import LintResult
from lint.status import LintStatus

def test_lint_result_to_string():
    """
    Test that a lint result is formatted as expected when converted to a string
    """
    info_result = LintResult(
        status=LintStatus.INFO,
        message="This is my lint result"
    )
    assert str(info_result) == "LintStatus.INFO: This is my lint result"

    warning_result = LintResult(
        status=LintStatus.WARNING,
        message="Another lint result"
    )
    assert str(warning_result) == "LintStatus.WARNING: Another lint result"

    error_result = LintResult(
        status=LintStatus.ERROR,
        message="Third result"
    )
    assert str(error_result) == "LintStatus.ERROR: Third result"
