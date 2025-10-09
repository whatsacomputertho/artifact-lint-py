from lint.config import LinterConfig
from lint.linter import Linter
from lint.status import LintStatus
from tests.mock import IntegerIsOdd, IntegerIsPrime, IntegerLinter

def test_linter_instantiation():
    """
    Ensure a linter, when instantiated, is instantiated as the correct type
    """
    linter = IntegerLinter(
        [
            IntegerIsOdd(),
            IntegerIsPrime()
        ]
    )
    assert isinstance(linter, Linter)
    assert isinstance(linter, IntegerLinter)

def test_linter_lint():
    """
    Ensure a linter runs the expected lint rules based on the given config
    """
    config = LinterConfig({
        "IntegerIsOdd": {
            "enabled": False
        },
        "IntegerIsPrime": {
            "enabled": True
        }
    })
    linter = IntegerLinter(
        [
            IntegerIsOdd(),
            IntegerIsPrime()
        ]
    )
    results = linter.lint(4, config=config)
    assert len(results) == 2
    assert results[0].status == LintStatus.INFO
    assert results[1].status == LintStatus.ERROR

    enabled = LinterConfig({
        "IntegerIsOdd": {
            "enabled": True
        },
        "IntegerIsPrime": {
            "enabled": True
        }
    })
    results = linter.lint(4, config=enabled)
    assert len(results) == 2
    assert results[0].status == LintStatus.ERROR
    assert results[1].status == LintStatus.ERROR
