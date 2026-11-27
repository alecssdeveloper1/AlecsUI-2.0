from __future__ import annotations

import shutil
import subprocess
from dataclasses import asdict, dataclass
from typing import Callable


@dataclass(frozen=True)
class ServiceDefinition:
    key: str
    unit: str
    title: str
    purpose: str
    protocol: str | None = None


# Fixed allowlist: HTTP callers cannot provide systemd unit names.
SERVICE_CATALOG: tuple[ServiceDefinition, ...] = (
    ServiceDefinition("ssh", "ssh.service", "SSH", "Remote shell access", "TCP"),
    ServiceDefinition("stunnel", "alecsui-stunnel.service", "Stunnel", "TLS wrapper for SSH", "TCP"),
    ServiceDefinition("ssh_ws", "ws-ssh.service", "SSH WebSocket", "Carries SSH over WebSocket", "TCP"),
    ServiceDefinition("udpgw", "badudp.service", "UDPGW", "UDP relay associated with SSH", "UDP"),
    ServiceDefinition("xray", "xray.service", "Xray", "Proxy engine for configured inbounds"),
    ServiceDefinition("openvpn_1194", "alecsui-ovpn@rx1194.service", "OpenVPN 1194", "VPN server instance", "TCP"),
    ServiceDefinition("openvpn_110", "alecsui-ovpn@rx110.service", "OpenVPN 110", "VPN server instance", "TCP"),
    ServiceDefinition("squid", "squid.service", "Squid", "HTTP proxy", "TCP"),
    ServiceDefinition("hysteria2", "alecsui-hy2.service", "Hysteria2", "QUIC-based proxy service", "UDP"),
    ServiceDefinition("wireguard", "alecsui-wg.service", "WireGuard", "VPN interface manager", "UDP"),
    ServiceDefinition("dns_tunnel", "alecsui-dns.service", "DNS tunnel", "DNS-based tunnel service", "UDP"),
    ServiceDefinition("fail2ban", "fail2ban.service", "Fail2ban", "Blocks sources matching configured abuse rules"),
    ServiceDefinition("panel_legacy", "tunnel-panel.service", "Legacy panel unit", "AlecsUI 1.x panel; inventory only", "TCP"),
)


@dataclass(frozen=True)
class ServiceState:
    key: str
    unit: str
    title: str
    purpose: str
    protocol: str | None
    state: str
    detail: str | None = None


Runner = Callable[..., subprocess.CompletedProcess[str]]


def _systemctl_runner(*args: str, timeout: float = 3.0) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["systemctl", *args],
        capture_output=True,
        text=True,
        check=False,
        timeout=timeout,
    )


class ServiceInventory:
    # Read-only systemd inspection. No mutation methods are implemented.

    def __init__(
        self,
        runner: Runner = _systemctl_runner,
        systemctl_available: bool | None = None,
    ) -> None:
        self._runner = runner
        self._systemctl_available = (
            bool(shutil.which("systemctl")) if systemctl_available is None else systemctl_available
        )

    def list_services(self) -> list[dict]:
        results: list[dict] = []
        for definition in SERVICE_CATALOG:
            state, detail = self._inspect(definition.unit)
            results.append(asdict(ServiceState(
                key=definition.key,
                unit=definition.unit,
                title=definition.title,
                purpose=definition.purpose,
                protocol=definition.protocol,
                state=state,
                detail=detail,
            )))
        return results

    def _inspect(self, unit: str) -> tuple[str, str | None]:
        if not self._systemctl_available:
            return "unsupported", "systemctl is not available on this host"
        try:
            result = self._runner("is-active", unit, timeout=3.0)
        except (OSError, subprocess.TimeoutExpired):
            return "unknown", "systemctl query failed or timed out"

        output = (result.stdout or result.stderr or "").strip()[:160]
        if result.returncode == 0:
            return "active", output or None
        if output in {"inactive", "failed", "activating", "deactivating"}:
            return output, None
        if "not-found" in output or "could not be found" in output.lower():
            return "not-installed", None
        return "unknown", output or "systemd returned an unclassified state"
