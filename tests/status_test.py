from lint.status import LintStatus

def test_lint_status_try_from_name():
    """
    Test that a LintStatus can be initialized from its name string
    """
    info_status, info_err = LintStatus.try_from_name("INFO")
    assert info_err == ""
    assert info_status == LintStatus.INFO

    warning_status, warning_err = LintStatus.try_from_name("WARNING")
    assert warning_err == ""
    assert warning_status == LintStatus.WARNING

    error_status, error_err = LintStatus.try_from_name("ERROR")
    assert error_err == ""
    assert error_status == LintStatus.ERROR

    invalid_status, invalid_err = LintStatus.try_from_name("FAILURE")
    assert len(invalid_err) > 0
    assert invalid_status is None

def test_lint_status_try_from_valid():
    """
    Test that a LintStatus can be initialized from its integer value
    """
    info_status, info_err = LintStatus.try_from_value(0)
    assert info_err == ""
    assert info_status == LintStatus.INFO

    warning_status, warning_err = LintStatus.try_from_value(1)
    assert warning_err == ""
    assert warning_status == LintStatus.WARNING

    error_status, error_err = LintStatus.try_from_value(2)
    assert error_err == ""
    assert error_status == LintStatus.ERROR

    invalid_status, invalid_err = LintStatus.try_from_value(3)
    assert len(invalid_err) > 0
    assert invalid_status is None
