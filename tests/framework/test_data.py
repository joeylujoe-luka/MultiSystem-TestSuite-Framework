from framework.data import load_yaml


def test_load_yaml(tmp_path):
    data_path = tmp_path / "data.yaml"
    data_path.write_text("name: demo\nitems:\n  - 1\n  - 2\n", encoding="utf-8")

    assert load_yaml(data_path) == {"name": "demo", "items": [1, 2]}
