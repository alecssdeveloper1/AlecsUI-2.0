import subprocess

from alecsui.services.inventory import SERVICE_CATALOG, ServiceInventory


def fake_runner(*args, **kwargs):
    unit = args[-1]
    if unit == "ssh.service":
        return subprocess.CompletedProcess(args, 0, stdout="active\n", stderr="")
    if unit == "xray.service":
        return subprocess.CompletedProcess(args, 3, stdout="inactive\n", stderr="")
    return subprocess.CompletedProcess(args, 4, stdout="not-found\n", stderr="")


def test_inventory_is_limited_to_catalog():
    inventory = ServiceInventory(runner=fake_runner, systemctl_available=True)
    items = inventory.list_services()
    assert len(items) == len(SERVICE_CATALOG)
    assert items[0]["unit"] == "ssh.service"
    assert items[0]["state"] == "active"
    assert items[4]["state"] == "inactive"


def test_inventory_reports_unsupported_host():
    inventory = ServiceInventory(systemctl_available=False)
    items = inventory.list_services()
    assert all(item["state"] == "unsupported" for item in items)
