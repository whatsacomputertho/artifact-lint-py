from lint.result import LintResult
from typing import Generic, TypeVar

T = TypeVar('T')

class LintRule(Generic[T]):
    """
    The LintRule class represents a rule that can be enforced against an
    artifact. When enforced, it produces a LintResult which describes the
    outcome of enforcing the rule.
    """
    def __init__(
            self,
            enabled: bool=True
        ) -> "LintRule":
        """
        Constructor for the LintRule class

        Args:
            enabled (bool): Whether the lint rule can be enforced
        
        Returns:
            LintRule: The initialized LintRule object
        """
        self.enabled = enabled

    def name(self) -> str:
        """
        Returns the name of the lint rule

        Returns:
            str: The name of the lint rule
        """
        return type(self).__name__

    def lint(
            self,
            artifact: T
        ) -> LintResult:
        """
        Enforces the lint rule against an artifact

        Args:
            artifact (T): An artifact to lint
        
        Returns:
            LintResult: The lint result
        """
        return LintResult(message="Not yet implemented")
