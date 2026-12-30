# Crescent P1  /  Twin eyelets

The 45 cm chain runs left to right through two closed eyelets formed in the upper rim of the rear tray. Both bores share one axis parallel to the pendant faces. The offset opening stays clear. The cover, exterior controls, USB-C port, board, hardware and battery retain the Profile B geometry.

## Housing dimensions

Dimensions are in millimetres in the original enclosure coordinates. +Y is up and +Z points toward the keys.

| Feature | Nominal dimensions |
| --- | --- |
| Main body | Ø42 × 17.70 |
| Height including eyes | 46.40 |
| Existing offset opening | Ø14.40 |
| Eyelet centers | (−6.00, 22.80, 2.20) and (+6.00, 22.80, 2.20) |
| Center spacing | 12.00 |
| Bore direction | X |
| Eyelet outside / inside diameter | 5.20 / 3.20 |
| Eyelet width along X | 2.10 |
| Bore lip / outer edge radius | 0.37 / 0.44 |
| Root blend radius | 0.82 |

The supports blend into the rear half alone. The rear tray mesh is one connected, closed solid. The nominal frontmost point of the rings is Z 4.80. The enclosure joint is at Z 5.22. Use the original Profile B front cover.

## Checking the fit

A 1.5 mm rose-gold cable chain runs through both bores. The 45 cm version has 240 links. The strand between the eyes is parallel to the faces. The two ends can move independently as the chain rises toward the neck. The eyelets set equal exit heights in the pendant's own coordinates. Friction, mass distribution and how the wearer moves can still tilt it.

The original and revised 45 cm views use the same camera and wearer. The revised model places the center about 12.6 mm lower. The fit was computed from a static drape over a single scan, with an approximate return beneath the hair. No clasp is modelled. Check that the chain's end fitting can pass through a finished 3.2 mm bore, or thread the chain before attaching the end fitting. Prototype the roots and check load, wear, plating allowance and comfort before production.

## Files

The [study renders](../../renders/Twin-Eyelets) show the revised rear tray. The mesh is in the release. Run python export_mm.py from Geometry with NumPy, Numba and scikit-image to rebuild it.

## Wearer attribution

Wearer adapted from [HSRD-100](https://huggingface.co/datasets/digitalrealitylab/HSRD-100), HSR0028-Body-058, by [Digital Reality Lab](https://www.digitalrealitylab.com/) (2025) via [HumanScanRepository](https://humanscanrepository.com/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The scan was cropped, smoothed, given a dark neckline and relit. The pendant and chain are additions. Keep this credit with published views of the wearer.
