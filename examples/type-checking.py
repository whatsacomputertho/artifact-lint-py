######
# Hack
#
# Make sibling modules visible to this nested executable
import os, sys
sys.path.insert(
    0,
    os.path.dirname(
        os.path.dirname(
            os.path.realpath(__file__)
        )
    )
)
# End Hack
######

from tests.mock import IntegerLinter, IntegerIsOdd, StringIsOddLength

"""
Example of how mypy can be used to enforce proper use of typed linters and
lint rules.

Here, IntegerIsOdd is a LintRule[int] while StringIsOddLength is a
LintRule[str].  IntegerLinter is a Linter[int].

If we run this using the vanilla python interpreter, we will hit an error
when we try to lint an integer since it has no __len__ implementation.

If we run this using a type-checking interpreter like mypy, this will fail
when it detects that StringIsOddLength has a different type annotation from
IntegerLinter.
"""

linter = IntegerLinter(
    [
        IntegerIsOdd(),
        StringIsOddLength() # Error from type checker
    ]
)
linter.lint(1) # Exception from vanilla python interpreter
