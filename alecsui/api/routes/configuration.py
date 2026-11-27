from typing import Any

from fastapi import APIRouter

from alecsui.services.configuration import AlecsUIConfiguration, scan_legacy_configuration

router = APIRouter(tags=["configuration"])


@router.post("/config/validate", summary="Validate an AlecsUI 2.0 configuration")
def validate_configuration(configuration: AlecsUIConfiguration) -> dict[str, Any]:
    return {"valid": True, "configuration": configuration.model_dump(mode="json")}


@router.post("/compatibility/scan", summary="Read-only preliminary legacy configuration scan")
def compatibility_scan(payload: dict[str, Any]) -> dict[str, Any]:
    return scan_legacy_configuration(payload)
