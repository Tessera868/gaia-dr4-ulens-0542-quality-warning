# Reproduce the internally locked Gaia DR4 follow-up screen

This folder is an addendum to the source-specific ULENS-0542 analysis, not a separate novel-object claim. Read REPORT.md for main conclusions, PROTOCOL.md and PRE_EPOCH_SHA256SUMS for selection and geometry frozen before held-out epoch retrieval. The pre-epoch protocol and geometry were preserved without changing the classification rules. Earlier progress checkpoints may describe incomplete retrieval; these are historical, not final outcomes.

## Offline replay

Python 3.12, standard library only. From parent folder:
    sha256sum -c astro-heldout/PRE_EPOCH_SHA256SUMS
    python astro-heldout/freeze_selection.py
    python astro-heldout/geometry_metadata.py
    python astro-heldout/analyze_screen.py
    python astro-heldout/counterpart_followup.py
    python astro-heldout/astrometry_sensitivity.py
    python astro-heldout/make_report.py

The geometry program reuses archived TAP CSV outputs if present. For the primary sample, screen_results.json contains all 16 frozen subjects and all gates, including the four ineligible and all negative cases. counterpart_results.json is descriptive post-screening follow-up on passes; this does not influence primary selection. astrometry_sensitivity.csv is a secondary geometry analysis independent of photometric passing, descriptive, not a population estimate. The files ending .xml.batchref point at exact combined original VOTable response files, decoded by integer source/transit IDs; where an individual final raw response exists, it is preferred. Combined CSV bodies and their exact per-source data extraction are archived. direct_batch_verification.log confirms no difference where both individual and combined AST response were independently available.

## Re-fetch and provenance

Original TAP queries are initial.adql, sea_indexed.adql, match.adql and main.adql. Metadata retrieval script and all input CSV responses archived. The pre-epoch field selection is explicitly in PROTOCOL.md. Direct DataLink endpoint is https://gea.esac.esa.int/data-server/data using RETRIEVAL_TYPE=EPOCH_ASTROMETRY or EPOCH_PHOTOMETRY, RELEASE=Gaia DR4, FORMAT=VOTABLE (AST) or CSV (G), DATA_STRUCTURE=DATAMODEL_GAIA, and ID equal to integer Gaia source ID (or comma-separated small batches). Fetch scripts preserve combined source responses and fallback to singles when official services are intermittently unavailable. Anonymous limit 50 sources per request (Gaia archive paper §4.4), batch size 4 here. Exact release parameter verified in VOTable BINARY2. Official final photometry supplied by direct release endpoint with exact integer IDs, not author provisional astrometry.

Selected 16 source IDs and catalogue alias facts derived from https://arxiv.org/src/2612.04044v1/anc/GaiaDR4_microlensing_events.csv. No claims based on exact-name novelty search; read PRIOR_ART.md.

## Attribution and data licenses

Original analysis code and prose are distinct from ESA Gaia/DPAC source observations. Gaia DR4 data distributed under CC BY-NC 3.0 IGO according to Gaia archive paper https://arxiv.org/abs/2612.02808 (§7.1), not MIT. Acknowledge European Space Agency Gaia mission and the Gaia Data Processing and Analysis Consortium per https://www.cosmos.esa.int/web/gaia-users/credits. Refer to data-provider terms for original data. Do not relicense original observations under MIT. Original scripts may be separately MIT-licensed in the existing repository at user's direction, if all credits for data remain.

No external message or posting; the primary screen is fully verified numerically but interpretations are candidate reliability warnings only.

## Independent replay, additional check
Run `python -B independent_selection.py` and `python -B independent_replay.py` from this directory. Both are separately authored with no imports from the original screening implementation. Independent selection/geometry counts and the full primary and counterpart classifications are checked against final tables. The supervising agent reran both from the public staging folder. See independent_selection.log and independent_replay.log, and INDEPENDENT_AUDIT.md. 
