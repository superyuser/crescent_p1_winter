# Tap demo for the nRF52840 DK

Test the interaction before paying for a custom flex. This is standalone bench code. It has no recorder, charger logic, live app association, product board definition or persistent pairing. Only the host encoder was compiled and exercised here. The Nordic SDK and DK were unavailable.

## Bench sequence

1. Use a powered Nordic nRF52840 DK with its NFC antenna fitted and the stock pin configuration for NFC. Pick a recent nRF Connect SDK release with the nrfxlib Type 2 tag library and Zephyr BT_LE_ADV_OPT_CONN. Provide the DK target below from an initialized NCS terminal in this directory. Check build diagnostics and the merged devicetree. The NFCT node must be enabled. The nfct-pins-as-gpios property must be absent.
2. Build with `west build -p always -b nrf52840dk/nrf52840 .`. Use the DK only. Flash with `west flash` after checking the connected target. The DK image uses DK board defaults. Do not load it onto Crescent.
3. Keep the serial monitor open. Confirm the startup message. Confirm there is no Crescent-A01 advertisement before a tap. Read with a phone NFC reader. Expect https://example.invalid/crescent/A01 as the decoded value. The deliberately unregistered address does not open a real app. The file demo.ndef contains the raw record, without a tag memory map.
4. Check for a 45 second advertising window in nRF Connect for Mobile. A field can trigger discovery even when the phone does not finish reading the record. Confirm the tag read separately. Let one window expire without connecting and verify the advertisement stops. Remove the phone and tap again.
5. Connect by name or filter on service 77e33201-95ea-4c41-904a-0acd2200a001. Read characteristic 77e33202-95ea-4c41-904a-0acd2200a001. It requires encryption. If the client reports insufficient encryption, initiate pairing in the test client and retry. Accept any system prompt. Expect ASCII C20 OK (hex 43 32 30 20 4F 4B). The demo does not retain a bond. A connected link can remain open after advertising stops. Disconnect before a new tap.

## Product integration still required

- Create a dedicated Raytac board port. Verify power, startup pins, debug access, clock sources, logging pins, NFC pin configuration, worst-case radio current and the hardware charge inhibit before powering the integrated module. Use an approved bench supply and inert pack arrangement.
- Replace TAP_PATH in src/ndef.h with a verified HTTPS host and setup route that you control. The encoder supplies the scheme. Configure Universal Links on iOS and verified App Links on Android with a browser fallback. The user accepts the phone prompt and the app scans for the setup service. BLE is a separate connection. The static A01 label is only for a single-device bench.
- In the product add deliberate owner confirmation, authenticated enrollment and re-enrollment policy, a short session timeout, key storage and privacy controls. Expose no recordings or controls before authorization. The current encrypted test read provides no proof of ownership. Any nearby reader can trigger the window.
- Rebuild the raw message on a host with `cc -std=c11 -Wall -Wextra -Werror test_ndef.c -o test_ndef` and run `./test_ndef`. This test covers URI encoding only.

[SDK Type 2 tag example](https://github.com/nrfconnect/sdk-nrf/blob/main/samples/nfc/record_launch_app/src/main.c) · [Zephyr GAP](https://docs.zephyrproject.org/latest/doxygen/html/group__bt__gap.html) · [GATT permissions](https://docs.zephyrproject.org/latest/doxygen/html/group__bt__gatt.html)
