# R30   /   startup and pulse screening

**Provisional selection only.** UNI-ROYAL 0402WGF330KTCE, C270612, 3.3 Ω ±1%, 62.5 mW. Run python3 r30_screen.py to regenerate the 162-row table using the Python standard library.

## Model

C8 charges through R30 from a prescribed linear ramp. The current during the ramp is C × slope × (1 − exp(−t/RC)), followed by exponential decay. The script integrates R × i² through the tail. It assigns all series loss to R30 and excludes U1 load, trace inductance, ESR, cable, actual U6 switching and any precharge. The steady low-line check separately includes loads. These calculations do not bound all transients.

The normal ramp follows TPS25947 equation 4 with 4.7 nF on dVdt. The 5 V rise takes about 11.75 ms. C8 is 10 µF nominal, with 5 and 12 µF added as sensitivity cases. R30 and C12 vary over initial tolerances. Short ramps and steps are analytical stress cases only. Do not force them into the board.

| 5 V change, C8 = 10 µF | Peak charge current | Peak R30 power | R30 event energy |
|---|---:|---:|---:|
| 11.75 ms nominal ramp | 4.26 mA | 0.0598 mW | 0.700 µJ |
| 100 µs ramp | 476 mA | 747 mW | 56.6 µJ |
| 10 µs ramp | 1.31 A | 5.64 W | 113.3 µJ |
| Ideal step | 1.52 A | 7.58 W | 125 µJ |

The 0402 series sheet gives a five-second overload test of 2.5 times the rated working voltage or the overload ceiling, whichever is lower. At 3.3 Ω, sqrt(P × R) gives about 0.454 V, and the test is about 1.135 V. The 50 V family ceiling cannot be used as the allowed continuous drop here. A five-second qualification test does not establish a repetitive microsecond pulse rating.

Under the earlier low-line assumptions of 4.40 V at J1 after cable loss, 98 mA separate input load, 2.4 mA U1 USB load and R30 at +1%, the calculated steady voltage at U1 pin 32 is 4.3846 V. Remaining series resistance budget after R30, including cable, is 2.667 Ω assuming 6 Ω total. This excludes temperature drift. VDDH is connected to +3V0 on this board.

## Remaining evidence

Capture the actual differential voltage across R30, the upstream supply and U1 VBUS on a current-limited bench setup with a battery simulator. Review normal startup, unplug, replug and recovery with worst-case load and effective capacitance. For each event, compute peak power and the integral of V²/R over time and record repetition interval, ambient temperature and resistance change. Obtain supplier confirmation for that pulse train or switch to a part with a documented pulse envelope and requalify. The USB overvoltage and restart issues remain separate holds.

## Sources

- [Exact MPN and specifications](https://www.lcsc.com/product-detail/Chip-Resistor-Surface-Mount_UNI-ROYAL-Uniroyal-Elec-0402WGF330KTCE_C270612.html)
- [UNI-ROYAL thick film family data](https://www.uni-royal.cn/en/images/userfile/file/1787191973c56505e6d9ab55c7.pdf)
- [TPS25947, section 7.3.5.1](https://www.ti.com/lit/ds/symlink/tps25947.pdf)
- [Nordic nRF52840 POWER specifications](https://docs.nordicsemi.com/r/bundle/ps_nrf52840/page/power.html)
- Existing Simulation/02_Startup.cir and Simulation/04_A63_low_line.cir parameters
