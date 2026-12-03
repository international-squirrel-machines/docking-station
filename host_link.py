"""Host-side capability snapshot for the proposed ISM Type-C dock."""

from dataclasses import dataclass
from enum import Enum


class Function(str, Enum):
    USB_EXPANSION = "usb_expansion"
    ETHERNET = "ethernet"
    DISPLAY = "display"
    HOST_CHARGING = "host_charging"


@dataclass(frozen=True)
class Observation:
    upstream_attached: bool = False
    hub_enumerated: bool = False
    ethernet_enumerated: bool = False
    display_mode_configured: bool = False
    display_sink_present: bool = False
    host_sink_contract: bool = False


def available_functions(observation: Observation) -> frozenset[Function]:
    """Translate a current-attachment snapshot into independent capabilities."""
    if not observation.upstream_attached:
        return frozenset()
    return frozenset(
        capability for capability, available in (
            (Function.USB_EXPANSION, observation.hub_enumerated),
            (Function.ETHERNET, observation.ethernet_enumerated),
            (Function.DISPLAY, observation.display_mode_configured and observation.display_sink_present),
            (Function.HOST_CHARGING, observation.host_sink_contract),
        ) if available
    )
