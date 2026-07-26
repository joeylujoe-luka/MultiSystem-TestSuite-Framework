from pathlib import Path

import pytest


@pytest.mark.precheck
@pytest.mark.p0
def test_product_profile_is_ready(product_profile):
    assert product_profile.product_key == "example-system"
    assert product_profile.product_name == "示例系统"


@pytest.mark.precheck
@pytest.mark.p1
def test_requirement_data_is_ready(data_loader):
    data_path = Path(__file__).with_name("example_health_data.yaml")
    data = data_loader(data_path)
    assert data["health_endpoint"].startswith("/")
    assert 200 in data["accepted_status_codes"]
