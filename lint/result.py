from lint.status import LintStatus

class LintResult:
    """
    The LintResult class represents the result of a lint rule after the rule
    has been enforced against an artifact. It includes a LintStatus indicating
    the severity of the result, and a message represented as a string.
    """
    def __init__(
            self,
            status: LintStatus=LintStatus.INFO,
            message: str=""
        ) -> "LintResult":
        """
        Constructor for the LintResult class

        Args:
            status (LintStatus): The status / severity of the lint result
            message (str): A message describing the lint result
        
        Returns:
            LintResult: The instantiated LintResult object
        """
        self.status = status
        self.message = message

    def summary(self) -> str:
        """
        Returns a summary of the lint result as a string

        Returns:
            str: The lint result summary
        """
        return f"{str(self.status)}: {self.message}"
