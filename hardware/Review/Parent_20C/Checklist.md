# Crescent P1 20C commissioning record

Read Review/Parent_10B/Checklist_10B.md for inherited items. Use an inert pack for mechanical tests.

## Digital checks complete

- [x] Compare 11 rigid and 3 flex artwork layers to 20B. Check A1 STEP placement, both ferrite contours and User.1 geometry.
- [x] Run main ERC, main DRC with schematic parity, separate F1 DRC and winding check. See exclusions in NFC/Checks.
- [x] Read back the closed and 6 mm open assemblies. Check NFC contacts, projected BLE exclusions, and the key, keeper and plunger travel samples.
- [x] Screen the prescribed wire paths at 121 heights each way. Check assembled wire solids at five heights. Record measurements in NFC/Checks.
- [x] Check guide placement against via copper and front pad boxes. Check nine combinations of free wire length at 25 heights each.
- [x] Check all eight STL files in Mechanical/Print_mm for closed, consistently oriented meshes.

## Physical checks pending

- [ ] Confirm single-layer FPC, coverlay registration and panelization with JLCPCB. Cut a backing trial. Check A1 clearance and A2 threading.
- [ ] Measure actual OD, allowable bend radius, build tolerances and solder envelopes. Inspect the guide floor, channel walls, seat and roof.
- [ ] Run the opening and closing test in NFC/Flex/Build.md. Log both leads in NFC/Checks/Service_trial.csv. Check button operation, seal contact, PCB retention and cable return.
- [ ] Compile and test the example on the Nordic DK. Check tag read, 45 s discovery window and encrypted read. The host NDEF check is inherited.
- [ ] Port to target hardware and check boot, programming, standby current, radio current and charger interlocks.
- [ ] Measure the final loop and tune C17/C18. Test multiple phones. Verify BLE sensitivity and audio performance with and without the coil.
- [ ] Implement verified links, owner confirmation and secure persistent enrollment.
- [ ] Resolve inherited mechanical, battery and thermal holds before release. No new thermal or RF analysis was run for 20C.
