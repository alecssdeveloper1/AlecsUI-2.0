from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health", summary="Application health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "alecsui-api", "version": "2.0.0-alpha.1"}
