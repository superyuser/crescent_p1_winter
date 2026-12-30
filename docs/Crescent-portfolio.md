# Crescent

## Overview

Crescent is a pendant for recording and bookmarking conversations without a phone. In ME 310, I could plan for interviews. I wanted a way to capture the impromptu feedback between them, too.

| Crescent on a 45 cm chain | Inside the pendant |
|:---:|:---:|
| ![Rose-gold finish study with two eyelets](Crescent-figures/Worn.png) | ![Cutaway showing the microphone, three switches, PCB and NFC coil](Crescent-figures/Cutaway.png) |

**P1 design** · 42 mm diameter · 17.7 mm body depth · 100 mAh battery · 64 MiB flash

At the target 64 kbit/s, three 40-minute interviews would use about 55 MiB before file overhead.

## PCB

The four-layer PCB wraps around the pendant’s opening. I put the three buttons and microphone on the front, with flash storage, charging and USB-C on the reverse.

[Download the 21F board and battery models](https://github.com/superyuser/crescent_p1_winter/releases/download/winter-21f/crescent_p1_winter_electronics.zip)

![Top and bottom placement map for the 66 components on the 21F board](Crescent-figures/PCB-placement.png)

**Recording path** · The design routes audio from the digital microphone through the nRF52840 to flash. NFC initiates setup and Bluetooth LE handles later sync.

## Mechanical

![Exploded view of the original Profile B housing, NFC flex, board, motor and battery](../renders/Profile-B/Exploded.png)

*Profile B assembly, before the eyelet revision. The NFC coil sits in the cover and the battery sits in the rear tray.*

I increased the shell depth from 15.85 to 17.70 mm to round the edges without moving the board or battery. The thinnest section at the battery seat has 0.78 mm of material in CAD.

![Profile B section showing the opening, electronics and remaining wall thickness](../renders/Profile-B/Section.png)

| Original chain path | Twin eyelets |
|:---:|:---:|
| ![Chain passing through the opening](../renders/Worn/D-Threading.png) | ![Chain passing through two eyelets in the rear tray](Crescent-figures/Eyelets.png) |

*Moving the chain to two eyelets freed the 14.4 mm opening. With the same 45 cm chain, the pendant hung about 13 mm lower in the static fit model.*

## Simulation

### USB input protection

The calculated cutoff stayed below 5.50 V. In a simulated fault starting just below cutoff, U1 reached 5.540 V with a 2.4 µs delay. That leaves the protection circuit under review.

![Simulated peak U1 voltage for two starting voltages and two protection delays](Crescent-figures/USB-transients.png)

### NFC tuning

The coil sits against ferrite inside the cover. I estimated how the matching capacitors would change with assembled inductance, leaving the final values open for measurement.

![Ten-turn NFC flex and calculated tuning capacitance at 13.56 MHz](Crescent-figures/NFC-tuning.png)

---

*Wearer renders adapted from [HSRD-100](https://huggingface.co/datasets/digitalrealitylab/HSRD-100), HSR0028-Body-058, [Digital Reality Lab](https://www.digitalrealitylab.com/) via [HumanScanRepository](https://humanscanrepository.com/), 2025, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The scan was cropped, smoothed, clothed and relit. The pendant and chain were added.*
