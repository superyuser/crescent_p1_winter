# Step 04 calculations

Run python sweep.py in this folder to regenerate the CSV files. No external modules are needed. These are DC endpoint calculations and charge budgets. No electrochemical model or claim of absolute safety is made.

## Inputs

YDL model 601020, specification YDL-JS-SP-601020 Rev A0, PDF page 5 (printed p. 3). The fitted thermistor is a custom option. The vendor offers 10 kΩ at 25 °C, B25/50 of 3435 K. Assume independent ±1% limits for each until the vendor supplies its R–T data. The approximation extrapolates below 25 °C. TI discusses B25/85 of 3435 K. Do not assume these curves coincide. See linked documents in Review/Crescent_Step04.pdf. TI BQ25185 Rev B tables 5.5 and 6-1, TLV7042 Rev J section 5.9, TPS7A02 Rev C electrical characteristics.

V_COLD = V3 × (R24 + R25 + R26) / (R23 + R24 + R25 + R26)

V_HOT = V3 × (R25 + R26) / (R23 + R24 + R25 + R26)

V_TS = I_TS × R_NTC. Cold stop and hot release use rising TS, so add half the modeled hysteresis width. Cold release and hot stop use falling TS, so subtract half. VIO is swept in both directions. T in °C = 1 / (1/298.15 + ln(R_NTC/R_25°C) / B) − 273.15.

## Files

- Thresholds.csv reports 1,024 endpoint combinations per transition, covering four independent resistors, V3, offset, hysteresis, TS current, nominal sensor resistance and beta. Min and max are per transition across different conditions. The nominal columns always use the same centered model. The one_sided sweep allocates the full 3–25 mV width to the edge under study as a sensitivity test. It does not double the real hysteresis as an operating prediction.
- Reference uses ±1% resistors, rail ±45 mV, comparator ±8 mV, centered 3–25 mV hysteresis and 36.5–39.5 µA. For stress use ±1.5% total resistor spread, rail ±100 mV and ±5 mV additional aggregate input error. This includes room for unmodeled leakage or ground shift, without certifying either. These expanded limits are selected sensitivity cases, not vendor guarantees. The rail must be in regulation. Check low rails and startup separately.
- Cell_error_budget.csv uses the coldest sensor stop minus error and hottest sensor stop plus error. Error is a total cell-to-sensor temperature budget in either direction. The assumed 3 °C is not measured. Extreme_inputs.csv identifies the endpoint vectors. In the extra stress case the maximum tolerable remaining temperature error before crossing a limit is 3.64 °C cold or 3.39 °C hot. Recalculate with real limits and allow margin for interlock response time.
- NTC_beta_approximation.csv models the unclamped TS voltage, and U3_TS_only.csv shows why the charger alone cannot enforce the narrower pack range. The U3 internal cold comparator may delay recovery from deep cold. Check the battery simulator after each fault.
- Charge_budget.csv and Timer_sensitivity.csv use 285–315 AΩ and independent ±1% R6 for a setting estimate. They do not include a guaranteed accuracy at 25 mA or predict a full cycle. The 110 mAh row corresponds to the separate nominal-capacity listing in YDL's table. Timer limits are typical. Fast charge and precharge timers are distinct. The 90 min precharge stage shares time with trickle. A TS fault suspends the internal charging timers. CE changes can reset a timer fault.
- For precharge, 7.05 mAh at the modeled low setting is an illustrative 90 min budget if all of that period were spent at 20% of fast current. Deep discharge, PCM cutoff and trickle require a separate fixture test and vendor instructions.
