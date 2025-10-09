from lint.config import LinterConfig

def test_linter_config_validation():
    """
    Test that linter config validation accepts valid configurations and fails
    expected invalid scenarios
    """
    # Valid config is valid
    valid_config = {
        "IntegerIsEven": {
            "enabled": False
        },
        "IntegerIsPrime": {
            "enabled": True
        }
    }
    valid, err = LinterConfig.validate_static(valid_config)
    assert valid
    assert len(err) == 0

    # Empty config is valid
    valid, err = LinterConfig.validate_static({})
    assert valid
    assert len(err) == 0

    # Non-pascal case rule names are invalid
    invalid_class_name = {
        "not_pascal_case": {
            "enabled": True
        }
    }
    valid, err = LinterConfig.validate_static(invalid_class_name)
    assert not valid
    assert len(err) > 0

    # Missing enabled property is invalid
    missing_enabled = {
        "MissingEnabled": {}
    }
    valid, err = LinterConfig.validate_static(missing_enabled)
    assert not valid
    assert len(err) > 0

def test_linter_config_enabled():
    """
    Test that linter config returns which lint rules are enabled and disabled
    as expected
    """
    valid_config = {
        "IntegerIsEven": {
            "enabled": False
        },
        "IntegerIsPrime": {
            "enabled": True
        }
    }
    config = LinterConfig(valid_config)
    assert not config.enabled("IntegerIsEven")
    assert config.enabled("IntegerIsPrime")
