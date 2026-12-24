# Small locked exploratory Gaia DR4 microlensing reliability screen

This is a narrowly scoped candidate warning survey, not a survey-wide prevalence estimate or proof of false microlensing events. Known positive control ULENS-0542 was recovered with all frozen gates from previously gathered official data; ULENS-0833 is a separate known Roman comparison previously checked with another projection criterion. Both are explicitly excluded from the new sample. The exact protocol and eligibility, source IDs and catalogue geometry were frozen before retrieving new epoch data, using time-stamped private checkpoints. This is not public preregistration. A second analysis implementation independently reproduced all frozen primary outcomes, AST-only results and six counterpart follow-ups from raw final Gaia data; see INDEPENDENT_AUDIT.md. This is an independent computational check, not peer review.

## Outcome for every selected source

| Event | Gaia ID | Group | Eligibility and outcome | Visits TP,FP,FN,TN | Failed gates |
|---|---|---|---|---:|---|
| GaiaDR4-ULENS-1029 | 5884675090474246016 | enriched | NO_PASS | 1,0,0,19 | min_two_tp; span; flux; off_event |
| GaiaDR4-ULENS-0746 | 4040615591965217408 | enriched | PASS | 6,0,2,19 | — |
| GaiaDR4-ULENS-0842 | 4068112109981216768 | enriched | missing or ambiguous components | — | — |
| GaiaDR4-ULENS-0222 | 4108406599788479360 | enriched | PASS | 4,0,0,21 | — |
| GaiaDR4-ULENS-0117 | 4116954512449209216 | enriched | NO_PASS | 2,0,2,25 | sens |
| GaiaDR4-ULENS-1036 | 4092509860666366592 | enriched | PASS | 6,0,1,18 | — |
| GaiaDR4-ULENS-1062 | 4040179253347301760 | enriched | PASS | 3,2,0,26 | — |
| GaiaDR4-ULENS-0934 | 4286455912066684672 | enriched | missing or ambiguous components | — | — |
| GaiaDR4-ULENS-0351 | 5961147361126982144 | enriched | NO_PASS | 1,4,0,27 | min_two_tp; span; spec; flux; off_event |
| GaiaDR4-ULENS-0987 | 4050516208818598144 | enriched | PASS | 5,0,0,19 | — |
| GaiaDR4-ULENS-0807 | 4065117521265192960 | enriched | PASS | 8,0,0,18 | — |
| GaiaDR4-ULENS-1072 | 4108952915271312768 | enriched | PASS | 5,0,1,19 | — |
| GaiaDR4-ULENS-0366 | 2198301121248515456 | comparison | NO_PASS | 3,1,0,45 | flux |
| GaiaDR4-ULENS-0322 | 4041430256973291648 | comparison | geometry/flux contrast out of range | — | — |
| GaiaDR4-ULENS-0307 | 4044354584230557312 | comparison | geometry/flux contrast out of range | — | — |
| GaiaDR4-ULENS-0899 | 4318866731734245504 | comparison | NO_PASS | 0,1,2,31 | min_two_tp; span; sens; blend; flux; off_event |

enriched: 12 frozen subjects, 10 geometry eligible, 10 completed, 7 PASS, 3 NO_PASS, 2 INELIGIBLE, 0 unavailable.

comparison: 4 frozen subjects, 2 geometry eligible, 2 completed, 0 PASS, 2 NO_PASS, 2 INELIGIBLE, 0 unavailable.

## Passing candidates and plausible interpretation

### GaiaDR4-ULENS-0746 — 4040615591965217408

Geometry: main catalogue pair; catalogue separation 762.170 mas, PA 48.44564°. Main primary G=18.377296; nominal two-source sum G=17.799734. Expected brightening 0.5776mag; classification threshold G≤18.001880. Final Gaia G/AST raw transits = 64/66; matched valid 61; 27 visits. TP/FP/FN/TN=[6, 0, 2, 19], static geometry=[6, 0, 2, 19]; 4 true positives outside ±4 level-0 timescales, span 1474.179 days. Median nominal G residual=0.09030mag; sensitivity 0.750, specificity 1.000.

| BJD(TCB)-2400000.5 | median G | median projected AL, mas | joint FoV | joint blend |
|---:|---:|---:|---:|---:|
| 57267.193195 | 17.85787 | 47.741 | 2 | 2 |
| 57642.990923 | 17.89316 | 53.622 | 2 | 2 |
| 58018.882844 | 17.88691 | 32.689 | 1 | 1 |
| 58394.643210 | 17.84402 | 12.253 | 2 | 2 |
| 58553.979485 | 17.96490 | 51.131 | 1 | 1 |
| 58741.371952 | 17.94111 | 51.440 | 1 | 1 |

Counterpart follow-up: 4040615587617010304; status NO_PASS; exact shared astrometric IDs 24, both blend counts 15/15, shared blend IDs 15; parent bright+near FoVs shared among these 9/9. Source association overlap supports a Gaia contamination warning but is not another independent telescope. Secondary near+bright counts 0; shared primary-secondary photometry IDs 0. Secondary outcome is exploratory follow-up and does not override the frozen primary-only gate.

Secondary photometry result: 46 FoVs, 44 valid matched, 19 visits; secondary gate confusion [0, 0, 1, 18], off-event TP 0, median residual from nominal combined G nanmag (NaN indicates no true positives). Secondary actual shared-blend joint bright-positive FoVs 0/0. This follow-up is descriptive and is retained when negative or too sparse.

### GaiaDR4-ULENS-0222 — 4108406599788479360

Geometry: main catalogue pair; catalogue separation 814.758 mas, PA 56.57146°. Main primary G=16.840550; nominal two-source sum G=16.259604. Expected brightening 0.5809mag; classification threshold G≤16.462935. Final Gaia G/AST raw transits = 70/72; matched valid 66; 25 visits. TP/FP/FN/TN=[4, 0, 0, 21], static geometry=[4, 0, 0, 21]; 4 true positives outside ±4 level-0 timescales, span 906.769 days. Median nominal G residual=0.06929mag; sensitivity 1.000, specificity 1.000.

| BJD(TCB)-2400000.5 | median G | median projected AL, mas | joint FoV | joint blend |
|---:|---:|---:|---:|---:|
| 57488.169094 | 16.40457 | 51.744 | 1 | 1 |
| 57793.352599 | 16.33679 | 15.399 | 2 | 2 |
| 58342.705052 | 16.29049 | 13.201 | 1 | 1 |
| 58394.937866 | 16.32101 | 52.863 | 1 | 1 |

Counterpart follow-up: 4108406599756474240; status NO_PASS; exact shared astrometric IDs 18, both blend counts 13/13, shared blend IDs 13; parent bright+near FoVs shared among these 5/5. Source association overlap supports a Gaia contamination warning but is not another independent telescope. Secondary near+bright counts 0; shared primary-secondary photometry IDs 0. Secondary outcome is exploratory follow-up and does not override the frozen primary-only gate.

Secondary photometry result: 55 FoVs, 53 valid matched, 19 visits; secondary gate confusion [0, 0, 0, 19], off-event TP 0, median residual from nominal combined G nanmag (NaN indicates no true positives). Secondary actual shared-blend joint bright-positive FoVs 0/0. This follow-up is descriptive and is retained when negative or too sparse.

### GaiaDR4-ULENS-1036 — 4092509860666366592

Geometry: SEAPipe pair; catalogue separation 428.423 mas, PA 313.82015°. Main primary G=18.894865; nominal two-source sum G=18.326069. Expected brightening 0.5688mag; classification threshold G≤18.525148. Final Gaia G/AST raw transits = 54/66; matched valid 53; 25 visits. TP/FP/FN/TN=[6, 0, 1, 18], static geometry=[6, 0, 1, 18]; 5 true positives outside ±4 level-0 timescales, span 1637.937 days. Median nominal G residual=0.01712mag; sensitivity 0.857, specificity 1.000.

| BJD(TCB)-2400000.5 | median G | median projected AL, mas | joint FoV | joint blend |
|---:|---:|---:|---:|---:|
| 57131.281310 | 18.36398 | 53.354 | 2 | 2 |
| 57298.155043 | 18.29782 | 17.799 | 1 | 1 |
| 57455.175694 | 18.34745 | 40.386 | 1 | 1 |
| 57830.569258 | 18.31320 | 22.549 | 2 | 2 |
| 58581.955577 | 18.31847 | 32.974 | 1 | 1 |
| 58769.218800 | 18.32904 | 34.724 | 2 | 2 |

Counterpart follow-up: no unique nominal source; status no unique main counterpart; exact shared astrometric IDs unavailable, both blend counts unavailable/unavailable, shared blend IDs unavailable; parent bright+near FoVs shared among these unavailable/unavailable. No unique nominal counterpart was available; no shared-source corroboration is claimed. Secondary near+bright counts unavailable; shared primary-secondary photometry IDs unavailable. Secondary outcome is exploratory follow-up and does not override the frozen primary-only gate.

### GaiaDR4-ULENS-1062 — 4040179253347301760

Geometry: main catalogue pair; catalogue separation 840.554 mas, PA 50.53564°. Main primary G=18.914850; nominal two-source sum G=18.600978. Expected brightening 0.3139mag; classification threshold G≤18.710833. Final Gaia G/AST raw transits = 75/75; matched valid 72; 31 visits. TP/FP/FN/TN=[3, 2, 0, 26], static geometry=[3, 2, 0, 26]; 1 true positives outside ±4 level-0 timescales, span 600.495 days. Median nominal G residual=0.08719mag; sensitivity 1.000, specificity 0.929.

| BJD(TCB)-2400000.5 | median G | median projected AL, mas | joint FoV | joint blend |
|---:|---:|---:|---:|---:|
| 57793.897924 | 18.67953 | 18.225 | 3 | 3 |
| 58342.409936 | 18.68817 | 44.095 | 2 | 2 |
| 58394.392913 | 18.69554 | 0.769 | 2 | 2 |

Counterpart follow-up: 4040179257506012672; status NO_PASS; exact shared astrometric IDs 23, both blend counts 18/19, shared blend IDs 18; parent bright+near FoVs shared among these 7/7. Source association overlap supports a Gaia contamination warning but is not another independent telescope. Secondary near+bright counts 0; shared primary-secondary photometry IDs 0. Secondary outcome is exploratory follow-up and does not override the frozen primary-only gate.

Secondary photometry result: 11 FoVs, 11 valid matched, 9 visits; secondary gate confusion [0, 0, 0, 9], off-event TP 0, median residual from nominal combined G nanmag (NaN indicates no true positives). Secondary actual shared-blend joint bright-positive FoVs 0/0. This follow-up is descriptive and is retained when negative or too sparse.

### GaiaDR4-ULENS-0987 — 4050516208818598144

Geometry: main catalogue pair; catalogue separation 362.434 mas, PA 137.55218°. Main primary G=18.815780; nominal two-source sum G=18.034802. Expected brightening 0.7810mag; classification threshold G≤18.308145. Final Gaia G/AST raw transits = 47/60; matched valid 46; 24 visits. TP/FP/FN/TN=[5, 0, 0, 19], static geometry=[5, 0, 0, 19]; 3 true positives outside ±4 level-0 timescales, span 1638.045 days. Median nominal G residual=0.10603mag; sensitivity 1.000, specificity 1.000.

| BJD(TCB)-2400000.5 | median G | median projected AL, mas | joint FoV | joint blend |
|---:|---:|---:|---:|---:|
| 57131.452410 | 18.14998 | 46.644 | 1 | 1 |
| 57297.719770 | 18.12516 | 16.849 | 1 | 1 |
| 57455.434921 | 18.17802 | 40.274 | 1 | 1 |
| 58582.390915 | 18.14083 | 30.096 | 1 | 1 |
| 58769.496948 | 18.14058 | 32.781 | 1 | 1 |

Counterpart follow-up: 4050516213016257664; status PASS; exact shared astrometric IDs 46, both blend counts 18/18, shared blend IDs 18; parent bright+near FoVs shared among these 5/5. Source association overlap supports a Gaia contamination warning but is not another independent telescope. Secondary near+bright counts 4; shared primary-secondary photometry IDs 0. Secondary outcome is exploratory follow-up and does not override the frozen primary-only gate.

Secondary photometry result: 24 FoVs, 21 valid matched, 13 visits; secondary gate confusion [4, 0, 0, 9], off-event TP 4, median residual from nominal combined G 0.09814mag (NaN indicates no true positives). Secondary actual shared-blend joint bright-positive FoVs 4/4. This follow-up is descriptive and is retained when negative or too sparse.

Secondary true-positive visits (BJD(TCB)-2400000.5, median G, projected AL mas):
- 57297.645770, G=18.13784, AL=16.511 mas.
- 57455.508935, G=18.14111, AL=40.792 mas.
- 57831.041624, G=18.12805, AL=24.897 mas.
- 58206.665229, G=18.12490, AL=21.695 mas.

### GaiaDR4-ULENS-0807 — 4065117521265192960

Geometry: main catalogue pair; catalogue separation 574.051 mas, PA 227.01701°. Main primary G=18.487440; nominal two-source sum G=17.887939. Expected brightening 0.5995mag; classification threshold G≤18.097764. Final Gaia G/AST raw transits = 60/63; matched valid 58; 26 visits. TP/FP/FN/TN=[8, 0, 0, 18], static geometry=[7, 0, 1, 18]; 7 true positives outside ±4 level-0 timescales, span 1638.611 days. Median nominal G residual=0.05496mag; sensitivity 1.000, specificity 1.000.

| BJD(TCB)-2400000.5 | median G | median projected AL, mas | joint FoV | joint blend |
|---:|---:|---:|---:|---:|
| 56912.539533 | 17.94126 | 38.020 | 1 | 1 |
| 57104.879675 | 17.96229 | 50.473 | 1 | 1 |
| 57270.198088 | 17.89369 | 9.214 | 2 | 2 |
| 57321.680381 | 17.97335 | 51.627 | 2 | 2 |
| 57865.681653 | 17.95468 | 56.299 | 1 | 1 |
| 58021.600393 | 17.94454 | 37.346 | 2 | 2 |
| 58397.434998 | 17.90125 | 21.912 | 1 | 1 |
| 58551.150385 | 17.87275 | 9.828 | 1 | 1 |

Counterpart follow-up: 4065117521315785600; status NO_PASS; exact shared astrometric IDs 23, both blend counts 15/15, shared blend IDs 15; parent bright+near FoVs shared among these 11/11. Source association overlap supports a Gaia contamination warning but is not another independent telescope. Secondary near+bright counts 1; shared primary-secondary photometry IDs 0. Secondary outcome is exploratory follow-up and does not override the frozen primary-only gate.

Secondary photometry result: 37 FoVs, 37 valid matched, 15 visits; secondary gate confusion [1, 0, 0, 14], off-event TP 1, median residual from nominal combined G 0.00832mag (NaN indicates no true positives). Secondary actual shared-blend joint bright-positive FoVs 1/1. This follow-up is descriptive and is retained when negative or too sparse.

### GaiaDR4-ULENS-1072 — 4108952915271312768

Geometry: main catalogue pair; catalogue separation 470.945 mas, PA 231.46176°. Main primary G=18.987288; nominal two-source sum G=18.275758. Expected brightening 0.7115mag; classification threshold G≤18.524793. Final Gaia G/AST raw transits = 53/64; matched valid 50; 25 visits. TP/FP/FN/TN=[5, 0, 1, 19], static geometry=[5, 0, 1, 19]; 4 true positives outside ±4 level-0 timescales, span 1644.678 days. Median nominal G residual=0.01662mag; sensitivity 0.833, specificity 1.000.

| BJD(TCB)-2400000.5 | median G | median projected AL, mas | joint FoV | joint blend |
|---:|---:|---:|---:|---:|
| 56909.469080 | 18.29238 | 22.765 | 1 | 1 |
| 57794.102532 | 18.30521 | 37.698 | 2 | 2 |
| 58018.817059 | 18.26352 | 1.666 | 1 | 1 |
| 58342.205374 | 18.30651 | 54.790 | 1 | 1 |
| 58554.147414 | 18.26534 | 5.692 | 1 | 1 |

Counterpart follow-up: 4108952919607930624; status PASS; exact shared astrometric IDs 26, both blend counts 17/17, shared blend IDs 17; parent bright+near FoVs shared among these 6/6. Source association overlap supports a Gaia contamination warning but is not another independent telescope. Secondary near+bright counts 7; shared primary-secondary photometry IDs 0. Secondary outcome is exploratory follow-up and does not override the frozen primary-only gate.

Secondary photometry result: 35 FoVs, 32 valid matched, 23 visits; secondary gate confusion [5, 0, 1, 17], off-event TP 4, median residual from nominal combined G 0.02744mag (NaN indicates no true positives). Secondary actual shared-blend joint bright-positive FoVs 7/7. This follow-up is descriptive and is retained when negative or too sparse.

Secondary true-positive visits (BJD(TCB)-2400000.5, median G, projected AL mas):
- 56909.543080, G=18.31739, AL=22.619 mas.
- 57642.999126, G=18.25438, AL=14.955 mas.
- 58342.131345, G=18.31144, AL=53.295 mas.
- 58394.401258, G=18.27676, AL=35.143 mas.
- 58741.380160, G=18.24832, AL=3.086 mas.

## Exact mutual peak associations

Among 6 passing primary sources with separate nominal counterpart AST available, 43/43 parent photometric bright+near FoV IDs were marked blended and also present with blended=true in the separately catalogued companion's final AST. The exact shared detection proves source associations are common, not two independent observations. The SEA-only 1036 candidate has no unambiguous nominal counterpart and is not included in this comparison. Two of the six counterparts (ULENS-0987 and ULENS-1072) independently satisfy the same descriptive recurrence/angle/flux/blend gate on their own G stream, including multiple contemporaneous bright visits; ULENS-0807 has one co-occurring near-bright secondary measurement, too few for the gate. The other three counterpart G streams do not yield this corroboration. This distinction is essential and none of the counterpart trials are included in the locked primary denominators.

## Descriptive independent check of astrometric flag geometry

The all-astrometry analysis (not the photometric warning gate) checks finite-angle FoVs for each of the 12 eligible sources. It gives 115 blended detections and 0 unblended detections at AL<58.9 mas, plus 100 blended and 621 unblended when projected AL is wider. Exactly 836 finite-angle rows out of 897 AST rows were used; 61 had no finite angles. The enriched group had [99,0,92,482] and comparison group [16,0,8,139] for (near+blend,near+unblended,wider+blend,wider+unblended). The low-amplitude comparison sources also have 15 and 1 close-projection blended detections, demonstrating that this flag alone is not a sufficient microlensing-contamination diagnosis. These are correlated observations; the count is not a significance test or estimate of population incidence. See astrometry_sensitivity.csv and the separate script.

## Limitations and source credits

High-significance objects were chosen from a Gaia-derived spurious signal statistic that partly depends on the same mission observations. This intentional enrichment makes the denominators conditional, not a population estimate; comparison controls are not proven unblended objects. Selection and threshold calibration relied on a previous positive case; this screen is internally frozen, not prospectively registered externally. Repeated scans/visits correlate. The scan-angle criterion is a 58.9 mas AL pixel heuristic, not an exact detector deblending law. Source positions/fluxes from Gaia and associations use the same instrument and can be affected by the contamination itself; the SEAPipe-only G estimates are uncalibrated and have no reliable quoted accuracy. Even with the catalogue's shared peak flag, a true lens or variable event may coexist. The method does not claim a discovery of new astronomical objects or decisive false-positive reclassification. The source aliases come from Wyrzykowski et al. arXiv:2612.04044v1 ancillary file. No external submission.

ESA Gaia DR4 public data, processed by DPAC, CC BY-NC 3.0 IGO, preserve credit: https://www.cosmos.esa.int/web/gaia-users/credits. Archive paper https://arxiv.org/abs/2612.02808, §7.1. General scan-angle prior https://arxiv.org/abs/2212.11971. Source environment processing and reliability limitations https://arxiv.org/abs/2612.03779. Catalogue https://arxiv.org/abs/2612.04044. Gaia instrument plate scale and astrometric flag definitions from ESA DR4 docs. Candidate warning should be presented for curator review, not as settled new astronomical discovery.

Replay: from this directory run python analyze_screen.py, then python counterpart_followup.py, then python astrometry_sensitivity.py, then python make_report.py. All exact raw official time-series bodies, per-source files and batch references are included. Individual or combined inline source IDs are parsed as integers; direct-vs-combined AST comparison for the eight duplicated retrievals had identical exact source/transit IDs, flags and finite scan angles (direct_batch_verification.log). Check PRE_EPOCH_SHA256SUMS from parent directory and final manifest. Protocol eligibility and gates unchanged after selection; only data retrieval and parsing implementation improved to accommodate combined official responses.
