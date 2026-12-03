# ISM Docking Station

This host-side design advances [#19](https://github.com/squirelworks/international-squirrel-machines/issues/19) and defines how the [portable](../laptop/README.md) can discover a future Type-C dock. The first form factor is a desktop dock with one upstream USB-C attachment and an external power source. Candidate downstream functions are a USB hub, an Ethernet adapter, and one DisplayPort output. Connector counts, enclosure dimensions, host lanes, charging wattage, and upstream power policy remain open.

## Host observations

Keep one observation per attachment and reset it when the upstream partner changes. Publish a port or function only when the governing protocol confirms it.

- **USB expansion:** the host has enumerated the downstream hub.
- **Ethernet:** the host has enumerated the Ethernet function. Network carrier and address configuration are separate.
- **Display:** DisplayPort alternate mode is configured and the sink reports hot-plug detect. Display pipeline setup remains the host's job.
- **Charging:** the power controller reports an active negotiated contract with the host as sink. Attachment alone does not indicate charging, and a source-role contract is not host charging.

Each observation can change independently. A display-only connection may still work while the USB hub fails enumeration. A self-powered dock may enumerate without supplying power to the portable. On upstream detach, clear published function availability immediately, including stale enumeration and power indications.

`host_link.py` provides a dependency-free mapping from those observations to host-visible capabilities. It makes no power-role requests and assigns no charging limits. The host must supply current attach, enumeration, alternate-mode, and power-controller observations.

## Follow-up validation

Verify that detach clears all functions, that delayed observations from a previous attachment cannot republish a function, and that unsuccessful alternate-mode negotiation leaves USB-only operation available. Record negotiated power role and actual capability enumeration against the first portable reference host before committing to an enclosure, port count, or charging rating.
