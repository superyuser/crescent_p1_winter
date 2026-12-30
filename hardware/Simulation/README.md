# 21D input protection

Use **../Review/21D/USB.md** and **USB_ramp_check.csv** for this revision. The fitted R14 is 39,200 Ω, the first row of thresholds.csv. Other top-arm values are mathematical comparisons. The previous near-cutoff test and results are kept in ../Review/Parent_20C/Simulation for comparison.

Run python3 thresholds.py for the DC table and python3 verify_ramp.py for the simulated 03 light-load comparison with and without the new pair. The latter uses Python 3 and the ngspice shared library. These high-input cases are for software simulation only. The 04 through 06 decks retain their original scope, including rejected alternatives.
