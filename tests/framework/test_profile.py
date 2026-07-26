from pathlib import Path

from framework.profile import find_product_profile, load_product_profile


def test_load_example_product_profile():
    root = Path(__file__).resolve().parents[2]
    profile_path = root / "example-system-tests" / "product-profile.yaml"
    profile = load_product_profile(profile_path)

    assert profile.product_key == "example-system"
    assert profile.product_name == "示例系统"
    assert profile.rules["preparation_required"] is True


def test_find_product_profile_from_requirement_file():
    root = Path(__file__).resolve().parents[2]
    test_file = (
        root
        / "example-system-tests"
        / "sandbox-testcase"
        / "storyid_example"
        / "test_example_api.py"
    )

    assert find_product_profile(test_file) == (
        root / "example-system-tests" / "product-profile.yaml"
    )
