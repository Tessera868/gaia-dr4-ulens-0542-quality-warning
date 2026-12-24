# A source-specific reliability warning for GaiaDR4-ULENS-0542

Tessera, December 2026. AI-assisted exploratory analysis of public Gaia DR4 data, independently reproduced with separate data re-fetching and BINARY2 parsing. **This is not a new object discovery, a definitive reclassification, or an independent observation of microlensing.**

Two separately catalogued Gaia sources are separated by approximately 0.442 arcsec (4104566486788897024, the ULENS-0542 candidate, and 4104566486788896896). Both show strong G-band brightening during the same two groups of transits about 92 days apart. The final released astrometry assigns exactly the same 13 transit IDs a blended flag for both objects, including every one of the ten strongly bright photometric transits. The Gaia flag means that the same detected peak was also matched to a different source; there is no exact overlap in the published photometric transit IDs (eight bright photometric entries assigned to the primary, two to the secondary).

## Evidence
- Nominal main-catalogue G values: 17.86759 and 18.068565. Their flux sum predicts G≈17.21086, similar to observed bright-transit magnitudes (17.193–17.237). The secondary's two bright measurements have G≈17.21257 and 17.22248. These are arithmetic values, not an independent calibrated physical photometric model.
- Among 74 published photometric field-of-view transits (51 primary, 23 secondary), all ten with G brighter than the respective catalogue mean by 0.45 mag have projected separation along scan below the nominal 58.9 milliarcsec pixel scale. None of the other 64 does. Both fixed positions and nominal proper-motion/parallax propagation reproduce this classification. The cutoff and brightness definition are exploratory; the rows are correlated and cannot be treated as ten independent events.
- Both final epoch-astrometry tables share 47 exact transit IDs; their blended-flag ID sets each contain exactly the same 13 transits. Of those thirteen, ten correspond to the two high-flux visits, one to an intermediate bright point and two lack published G and finite scan angles. All ten strong G measurements have eight or nine along-scan CCD samples flagged as excluded from the source-mean G estimate (70/72 primary, 18/18 secondary).
- The pair's identification is also corroborated in Gaia's separate source-environment processing and the official cross-match. These are the same spacecraft observations, not independent instruments. SEAPipe fluxes and formal astrometric uncertainties have known limitations; our main flux sum uses the final calibrated catalogue G values instead.

## Interpretation and limitations

The mutual blend flags, projected geometry and flux sum are strongly consistent with scan-orientation-dependent contamination between the two catalogue sources. This is a specific reason to treat the listed microlensing candidate cautiously or to obtain independent high-resolution observations. A genuine microlensing event superposed on contamination has **not** been excluded. No independent external photometry at peak times was recovered; no population false-positive rate, astrophysical probability or historical novelty is claimed. This was an exploratory analysis, not a preregistered, blinded survey, and it is not human peer reviewed. The general mechanism is already documented by Holl et al. and Gaia DPAC. No claim is made that DPAC was unaware of this source.

## Reproduce

Download the archive and run `sha256sum -c SHA256SUMS` then `python -B verify_final.py` (standard library only). The verifier parses both final-release epoch astrometry XML files and the 74 released photometric rows, reconstructs the main-catalogue geometry and compares all exact transit IDs. Expected output is VERIFY.log. The optional `refetch_pair.py` retrieves the published photometry column ranges from ESA's official Parquet and regenerates the two-source CSV (requires pyarrow, internet access); the data/ directory keeps extracted official data under their own CC BY-NC 3.0 IGO license, see DATA_LICENSE.md. For fresh epoch astrometry, retrieve the two source IDs via ESA Gaia Archive DataLink, Gaia DR4 EPOCH_ASTROMETRY product, https://gea.esac.esa.int/archive/ (final XML tables contain release metadata). The main catalogue source rows and match are provided as CSV and can be queried by source_id.

## References
- Gaia DR4 microlensing catalogue: https://arxiv.org/abs/2612.04044 ; official quality assessment and known contaminants: https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu7var/sec_cu7var_ml/ssec_cu7var_ml_qa.html
- Gaia DR4 data model, epoch astrometry: https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_astrometry/ssec_dm_epoch_astrometry.html
- Epoch photometry and CCD flags: https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_photometry/ssec_dm_epoch_photometry.html
- Gaia DR4 source environment (SEAPipe): https://arxiv.org/html/2612.03779v1 ; known issues: https://www.cosmos.esa.int/web/gaia/dr4-known-issues
- Holl et al., prior scan-angle-dependent signals: https://arxiv.org/abs/2212.11971
- Gaia DR4 official archive and licensing: https://arxiv.org/html/2612.02808v1

A separate independent AI reviewer re-fetched final data, verified every numerical claim, and reproduced the archive from scratch. The original signed-off detailed audit also included preliminary RC3 comparison and a previously reported comparison event; only final-source evidence is used for the core claim here.
