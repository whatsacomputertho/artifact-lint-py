from lint.result import LintResult
from lint.rule import LintRule
from lint.status import LintStatus

class IntegerIsEven(LintRule[int]):
    def lint(self, artifact: int) -> LintResult:
        if artifact % 2 == 0:
            return LintResult(
                status=LintStatus.INFO,
                message=f"({self.name()}) Integer was even: {artifact}"
            )
        return LintResult(
            status=LintStatus.ERROR,
            message=f"({self.name()}) Integer was odd: {artifact}"
        )

def test_lint_rule_name():
    generic_lint_rule = LintRule()
    assert generic_lint_rule.name() == "LintRule"

    integer_is_even = IntegerIsEven()
    assert integer_is_even.name() == "IntegerIsEven"

def test_lint_rule_lint():
    generic_lint_rule = LintRule()
    assert str(
        generic_lint_rule.lint(None)
    ) == "LintStatus.INFO: Not yet implemented"

    integer_is_even = IntegerIsEven()
    assert str(
        integer_is_even.lint(2)
    ) == "LintStatus.INFO: (IntegerIsEven) Integer was even: 2"
