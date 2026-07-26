from framework.http_client import redact_headers


def test_redact_sensitive_headers():
    headers = redact_headers(
        {
            "Authorization": "Bearer secret",
            "Cookie": "session=secret",
            "Content-Type": "application/json",
        }
    )

    assert headers["Authorization"] == "***"
    assert headers["Cookie"] == "***"
    assert headers["Content-Type"] == "application/json"
