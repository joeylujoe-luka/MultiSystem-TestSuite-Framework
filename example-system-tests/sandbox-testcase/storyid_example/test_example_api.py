from pathlib import Path

import pytest


@pytest.mark.api
@pytest.mark.smoke
@pytest.mark.p0
@pytest.mark.story("example")
def test_health_endpoint(api_client, data_loader):
    data = data_loader(Path(__file__).with_name("example_health_data.yaml"))
    response = api_client.get(data["health_endpoint"])
    assert response.status_code in data["accepted_status_codes"]
