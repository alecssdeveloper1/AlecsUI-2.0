from fastapi import APIRouter, Request

router = APIRouter(tags=["services"])


@router.get("/services", summary="Read-only service inventory")
def list_services(request: Request) -> dict:
    return {"items": request.app.state.service_inventory.list_services()}
