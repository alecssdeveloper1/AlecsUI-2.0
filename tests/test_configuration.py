from fastapi.testclient import TestClient
from pydantic import ValidationError
import pytest

from alecsui.main import app
from alecsui.services.configuration import AlecsUIConfiguration, scan_legacy_configuration

client = TestClient(app)


def test_configuration_validates_catalog_service_and_port():
    config = AlecsUIConfiguration.model_validate({
        "services": {"ssh": {"enabled": True, "port": 2222, "protocol": "TCP"}}
    })
    assert config.services["ssh"].port == 2222


@pytest.mark.parametrize("payload", [
    {"services": {"ssh": {"port": 0}}},
    {"services": {"unknown": {"enabled": True}}},
    {"services": {"ssh": {"extra": True}}},
    {"schema_version": "1.9.7"},
])
def test_configuration_rejects_invalid_data(payload):
    with pytest.raises(ValidationError):
        AlecsUIConfiguration.model_validate(payload)


def test_legacy_scan_recognizes_subset_but_does_not_import():
    result = scan_legacy_configuration({
        "version": "1.9.7",
        "services": {"ssh": {"enabled": True, "port": 2222}},
    })
    assert result["status"] == "recognized-subset"
    assert result["automatic_import"] is False
    assert result["read_only"] is True


def test_legacy_scan_flags_executable_and_unknown_settings():
    result = scan_legacy_configuration({
        "version": "1.9.7",
        "services": {"ssh": {"command": "unsafe", "legacy_mode": True}},
    })
    assert result["status"] == "review-required"
    assert {item["level"] for item in result["findings"]} == {"unsupported", "review"}


def test_configuration_api_endpoints():
    valid = client.post("/api/v1/config/validate", json={"services": {"ssh": {"port": 22}}})
    invalid = client.post("/api/v1/config/validate", json={"services": {"ssh": {"port": 70000}}})
    scan = client.post("/api/v1/compatibility/scan", json={"version": "1.9.7", "services": {}})
    assert valid.status_code == 200 and valid.json()["valid"] is True
    assert invalid.status_code == 422
    assert scan.status_code == 200 and scan.json()["read_only"] is True
