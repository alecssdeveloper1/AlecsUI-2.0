from __future__ import annotations

from enum import Enum
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator

from alecsui.services.inventory import SERVICE_CATALOG


class Protocol(str, Enum):
    tcp = "TCP"
    udp = "UDP"


class ServiceConfiguration(BaseModel):
    model_config = ConfigDict(extra="forbid")

    enabled: bool = False
    port: int | None = Field(default=None, ge=1, le=65535)
    protocol: Protocol | None = None


class AlecsUIConfiguration(BaseModel):
    model_config = ConfigDict(extra="forbid")

    schema_version: Literal["2.0"] = "2.0"
    services: dict[str, ServiceConfiguration] = Field(default_factory=dict)

    @field_validator("services")
    @classmethod
    def known_services(cls, value: dict[str, ServiceConfiguration]) -> dict[str, ServiceConfiguration]:
        unknown = set(value) - KNOWN_SERVICE_KEYS
        if unknown:
            raise ValueError(f"Unknown service keys: {', '.join(sorted(unknown))}")
        return value


KNOWN_SERVICE_KEYS = frozenset(item.key for item in SERVICE_CATALOG)
SERVICE_BY_KEY = {item.key: item for item in SERVICE_CATALOG}
SUPPORTED_SERVICE_FIELDS = frozenset({"enabled", "port", "protocol"})
SENSITIVE_LEGACY_FIELDS = frozenset(
    {"command", "commandline", "exec", "script", "shell", "password", "secret", "token"}
)


def scan_legacy_configuration(payload: dict[str, Any]) -> dict[str, Any]:
    """Conservatively inspect legacy JSON, without applying or executing it."""
    findings: list[dict[str, str]] = []
    services = payload.get("services")
    if not isinstance(services, dict):
        findings.append({
            "level": "review",
            "path": "services",
            "message": "Missing or invalid services object; legacy format needs manual review.",
        })
        services = {}

    for service_key, settings in services.items():
        path = f"services.{service_key}"
        if service_key not in KNOWN_SERVICE_KEYS:
            findings.append({
                "level": "review",
                "path": path,
                "message": "Service is not in the AlecsUI 2.0 catalog.",
            })
            continue
        if not isinstance(settings, dict):
            findings.append({
                "level": "review",
                "path": path,
                "message": "Service settings must be an object.",
            })
            continue
        try:
            parsed_settings = ServiceConfiguration.model_validate(settings)
            expected_protocol = SERVICE_BY_KEY[service_key].protocol
            if parsed_settings.protocol and expected_protocol and parsed_settings.protocol.value != expected_protocol:
                raise ValueError(f"protocol must be {expected_protocol}")
        except (ValidationError, ValueError) as exc:
            findings.append({
                "level": "review",
                "path": path,
                "message": f"Settings fail 2.0 validation: {exc}",
            })
        for field in settings:
            normalized_field = str(field).lower()
            if normalized_field in SENSITIVE_LEGACY_FIELDS:
                findings.append({
                    "level": "unsupported",
                    "path": f"{path}.{field}",
                    "message": "Executable or secret-bearing legacy settings are not imported.",
                })
            elif normalized_field not in SUPPORTED_SERVICE_FIELDS:
                findings.append({
                    "level": "review",
                    "path": f"{path}.{field}",
                    "message": "Setting is not recognized by the 2.0 configuration model.",
                })

    for field in payload.keys() - {"version", "schema_version", "services"}:
        findings.append({
            "level": "review",
            "path": str(field),
            "message": "Top-level field is not recognized by the preliminary scanner.",
        })

    version = payload.get("version", payload.get("schema_version", "unknown"))
    if str(version) != "1.9.7":
        findings.append({
            "level": "review",
            "path": "version",
            "message": "Expected source version 1.9.7; scanner results may not apply.",
        })
    return {
        "source_version": str(version),
        "status": "review-required" if findings else "recognized-subset",
        "read_only": True,
        "automatic_import": False,
        "findings": findings,
        "note": "This preliminary scan does not establish full AlecsUI 1.9.7 compatibility.",
    }
