import json

from framework.config import load_test_config


def test_missing_test_config_returns_empty_dict(tmp_path):
    assert load_test_config(tmp_path, "missing", "uat") == {}


def test_explicit_test_config_is_loaded(tmp_path):
    config_path = tmp_path / "uat.json"
    config_path.write_text(
        json.dumps({"api": {"base_url": "https://example.test"}}),
        encoding="utf-8",
    )

    config = load_test_config(
        project_root=tmp_path,
        product_key="ignored",
        environment="uat",
        explicit_path=str(config_path),
    )
    assert config["api"]["base_url"] == "https://example.test"
