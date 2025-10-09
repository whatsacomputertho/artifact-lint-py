from jsonschema import validate, ValidationError
from lint.rule import T
from typing import Generic, Any

DEFAULT_LINTER_CONFIG_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "patternProperties": {
        "^[A-Z][a-zA-Z0-9]*$": {
            "type": "object",
            "required": [ "enabled" ],
            "properties": {
                "enabled": {
                    "type": "boolean"
                }
            }
        }
    }
}
"""
The default schema for a linter config. Lint rule class names are the keys,
and we validate that the enabled property is a boolean
"""

class LinterConfig(Generic[T]):
    """
    The LinterConfig class represents the configuration for a linter
    """
    @staticmethod
    def validate_static(
            config: dict[str, Any],
            schema: dict[str, Any]=DEFAULT_LINTER_CONFIG_SCHEMA
        ) -> tuple[bool, str]:
        """
        Validates a LinterConfig dictionary

        Args:
            config (dict): The linter config dictionary
            schema (dict): The linter config JSON schema dictionary
        
        Returns:
            bool: Whether the config dict was valid
            str: Error message if the config dict was invalid
        """
        try:
            validate(schema=schema, instance=config)
        except ValidationError as ve:
            return False, str(ve)
        return True, ""

    def __init__(
            self,
            config: dict[str, Any],
            schema: dict[str, Any]=DEFAULT_LINTER_CONFIG_SCHEMA
        ):
        """
        Constructor for the LinterConfig class

        Args:
            config (dict): The linter config dictionary
            schema (dict): The linter config JSON schema dictionary
        
        Returns:
            LinterConfig: The initialized linter config object
        """
        # Validate the linter config
        valid, err = LinterConfig.validate_static(config, schema)
        if not valid:
            raise ValidationError(err)
        
        # If valid, save the config & schema as object properties
        self.config = config
        self.schema = schema

    def validate(self) -> tuple[bool, str]:
        """
        Validates a LinterConfig instance
        
        Returns:
            bool: Whether the config dict was valid
            str: Error message if the config dict was invalid
        """
        return LinterConfig.validate_static(self.config, self.schema)

    def enabled(self, rule: str) -> bool:
        """
        Determines whether a given lint rule is enabled in the lint config

        Args:
            rule (str): The name of the lint rule
        
        Returns:
            bool: Whether the lint rule is enabled
        """
        for key in self.config.keys():
            if rule == str(key):
                return self.config.get(key, {}).get("enabled", False)
        return False
