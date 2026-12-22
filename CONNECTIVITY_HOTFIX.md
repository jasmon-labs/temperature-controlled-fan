# Connectivity verification hotfix

The previous generator used `are_pins_connected()` to verify every local-label net. In the installed kicad-sch-api version this produced false negatives for the label-only connection strategy and prevented the schematic from being saved.

This hotfix:
- Uses the documented `add_label(..., pin=(reference, pin_number))` method to anchor each local label to the exact component pin.
- Checks that every referenced pin has a resolvable coordinate.
- Checks that every requested label was created and counted.
- Removes the incorrect assumption that the API's direct connectivity query must report label-based connectivity.
- Explicitly requires KiCad ERC/netlist inspection as the independent electrical verification step.

This does not suppress actual symbol/pin-location failures, and it does not claim the circuit is ERC-clean or fabrication-ready.
