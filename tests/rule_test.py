from lint.result import LintResult
from lint.rule import LintRule
from lint.status import LintStatus
from tests.mock import IntegerIsOdd, IntegerIsPrime

def test_lint_rule_name():
    generic_lint_rule = LintRule()
    assert generic_lint_rule.name() == "LintRule"

    integer_is_even = IntegerIsOdd()
    assert integer_is_even.name() == "IntegerIsOdd"

def test_lint_rule_lint():
    generic_lint_rule = LintRule()
    assert str(
        generic_lint_rule.lint(None)
    ) == "LintStatus.INFO: Not yet implemented"

    integer_is_even = IntegerIsOdd()
    assert str(
        integer_is_even.lint(337)
    ) == "LintStatus.INFO: (IntegerIsOdd) Integer is odd: 337"
