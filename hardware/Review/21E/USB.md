# USB input check for Crescent 21D

**Status — bench prototype.** The static divider fits the selected 5.25–5.50 V trip window. A simulated light-load fault still takes U1 outside the 5.50 V recommended VBUS operating range. The new pair increases this peak by about 34 mV in the near-trip example. Use a verified, current-limited, regulated 5.00 V fixture for initial testing with the cell disconnected. Resolve protection before relying on arbitrary supplies. Do not inject the simulated fault into a populated board.

## What changed

R14 connects VBUS_RAW to U6 OVLO. R15 connects OVLO to ground. R14 is 39.2 kΩ and R15 is 11.3 kΩ. Both are Yageo RT 0603 parts, 0.1%, 25 ppm/K. R30 stays at 3.3 Ω. The nominal divider current at 5.00 V is 99.0 µA. A change in either arm calls for a fresh threshold calculation.

The DC model uses Vtrip = Vpin × (1 + R14 / R15) + Ileak × R14. It applies independent ±0.25% extremes to each arm, combining ±0.10% initial tolerance with ±25 ppm/K over 60 K. U6 pin leakage is swept through ±0.1 µA. The TI pin limits are 1.183–1.223 V rising and 1.076–1.116 V falling. See U6_corners.csv for all 32 cases.

| Input at J1 | Minimum | Typical | Maximum |
| --- | ---: | ---: | ---: |
| Rising cutoff | 5.2625 V | 5.3628 V | 5.4908 V |
| Falling reset | 4.7861 V | 4.8712 V | 5.0108 V |

Only 9.18 mV remains between the latest static cutoff and 5.50 V. These calculations exclude soldering drift, aging and dynamic overshoot. After a trip the circuit may stay off at 5.00 V until unplugged. It can also disconnect a high but otherwise valid USB source. Check threshold and restart on a protected fixture.

## What the transient check means

The inherited behavioral ngspice case ramps U6 IN toward 9 V at 0.055 V/µs. It uses the latest modeled rising cutoff, a light CE bias load, nominal capacitors and an assumed 5 ns turn-off decay. The 1.2 µs delay is TI's typical OVLO response. The 2.4 µs case is a sensitivity assumption. Neither supplies an upper bound. The near-trip case deliberately initializes just 0.1 mV below each revision's modeled cutoff. This is a stress case, distinct from a normal 5 V attachment.

| Starting condition | Delay | 20C U1 peak | 21D U1 peak |
| --- | ---: | ---: | ---: |
| 5.25 V | 1.2 µs | 5.364 V | 5.380 V |
| 5.25 V | 2.4 µs | 5.396 V | 5.413 V |
| Near each revision's cutoff | 1.2 µs | 5.478 V | **5.511 V** |
| Near each revision's cutoff | 2.4 µs | **5.506 V** | **5.540 V** |

The earlier 5.506 V result was reproduced before comparing the revised case. The model omits breaker and fast-trip action, uses estimated parasitics and imposes the source ramp. The predicted excursions are a reason to review margin. They do not establish actual stress or damage. Verify with an isolated protection test circuit and a representative dummy load before any fault testing with the MCU, battery or computer attached. If the requirement is to stay below 5.50 V throughout that fault, revisit the protection circuit before manufacture.

See USB_ramp_check.csv for full results. Simulation/verify_ramp.py in the KiCad archive repeats the comparison using Python 3 and libngspice.so.0. No hardware was tested.

[TI TPS25947, electrical and timing limits on pages 9 and 11](https://www.ti.com/lit/ds/symlink/tps25947.pdf) · [Nordic nRF52840 recommended conditions](https://docs.nordicsemi.com/r/bundle/ps_nrf52840/page/recommended_op_conditions.html)
