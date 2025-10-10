import math
from lint.config import LintRuleConfig
from lint.linter import Linter
from lint.result import LintResult
from lint.rule import LintRule, DEFAULT_LINT_RULE_CONFIG
from lint.status import LintStatus

class IntegerIsOdd(LintRule[int]):
    """
    Test whether an integer is odd
    """
    def lint(
            self,
            artifact: int,
            config: LintRuleConfig[int]=DEFAULT_LINT_RULE_CONFIG,
            **kwargs
        ) -> LintResult:
        if artifact % 2 == 0:
            return LintResult(
                status=LintStatus.ERROR,
                message=f"({self.name()}) Integer is even: {artifact}"
            )
        return LintResult(
            status=LintStatus.INFO,
            message=f"({self.name()}) Integer is odd: {artifact}"
        )

class IntegerIsPrime(LintRule[int]):
    """
    Test whether an integer is prime using trial division
    """
    def lint(
            self,
            artifact: int,
            config: LintRuleConfig[int]=DEFAULT_LINT_RULE_CONFIG,
            **kwargs
        ):
        if artifact <= 1:
            return LintResult(
                status=LintStatus.ERROR,
                message=f"({self.name()}) Integer is not prime: {artifact}"
            )
        for i in range(2, int(math.sqrt(artifact)) + 1):
            if artifact % i == 0:
                return LintResult(
                    status=LintStatus.ERROR,
                    message=f"({self.name()}) Integer is not prime: {artifact}"
                )
        return LintResult(
            status=LintStatus.INFO,
            message=f"({self.name()}) Integer is prime: {artifact}"
        )

class IntegerLinter(Linter[int]):
    """
    A linter for linting integers
    """
    pass

class StringIsOddLength(LintRule[str]):
    """
    Tests whether the length of a string is odd
    """
    def lint(self, artifact: str):
        if len(artifact) % 2 == 0:
            return LintResult(
                status=LintStatus.ERROR,
                message=f"({self.name()}) String is even length: {artifact}"
            )
        return LintResult(
            status=LintStatus.INFO,
            message=f"({self.name()}) String is odd length: {artifact}"
        )
