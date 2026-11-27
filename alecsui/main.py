from fastapi import FastAPI

from alecsui.api.routes.configuration import router as configuration_router
from alecsui.api.routes.health import router as health_router
from alecsui.api.routes.services import router as services_router
from alecsui.services.inventory import ServiceInventory

app = FastAPI(
    title="AlecsUI API",
    version="2.0.0-alpha.1",
    description="New AlecsUI backend. Alpha foundation; read-only operations only.",
)
app.state.service_inventory = ServiceInventory()
app.include_router(health_router)
app.include_router(services_router, prefix="/api/v1")
app.include_router(configuration_router, prefix="/api/v1")
