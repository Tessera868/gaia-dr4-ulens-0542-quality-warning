# Independent computational audit

A second analyst independently implemented a binary2 XML decoder (BytesIO/struct, not the submitted parser) and independent CSV/state/geometry calculations and replayed every frozen subject from raw official final Gaia DR4 observations. This is an independent computation, not peer review and not independent telescope observations.

**PASS all primary results.** All 12 eligible sources match the submitted n_photo, n_ast, n_match, n_visits, confusion counts, all gate values including proper-motion/static calculations, bright-positive visit span, median residual and off-event counts. All four geometry-ineligible subjects were retained. The independent re-run yields enriched 7 PASS/3 NO_PASS/2 INELIGIBLE and low-amplitude comparison 0 PASS/2 NO_PASS/2 INELIGIBLE. No missing eligible primary. Comparison 0366 fails only flux residual=0.20670372 mag, 2 off-event bright true positives; 0899 fails recurrence/span/sensitivity/blend/flux/off-event. These are not negative ground-truth labels.

**PASS all AST-only results.** The independent decoder obtains [TP115, FP0, FN100, TN621] over 836 usable of 897 raw AST rows, 61 without finite usable angles. Enriched [99,0,92,482] +42 missing; low comparison [16,0,8,139] +19 missing. Counts are descriptive and correlated.

**PASS all six counterpart data streams.** Independent matched G/AST counts and secondary gate/confusion agree. All six counterpart pairs share zero exact photometry transit IDs; all 43/43 joint high/near primary G observations share actual blended AST IDs with their separately catalogued counterpart. Five full primary/secondary blended-ID sets match exactly; in 1062 primary18/secondary19 and all18 shared.

ULENS-0987 secondary 24 photometric /57 AST /21 matched /13 visits [4,0,0,9], 4 joint IDs 89182535969331082,38917471958868641,68412111541527722,47646712059195519, no shared primary photometry. Nine of its published G FoVs fall in the shared AST blend-ID set; only four meet joint high/near. Two co-occurring bright visits within .0739995801 and .0740140652 d of primary measurements. Both component streams pass the descriptive gate.

ULENS-0807 secondary 37 G /61 AST /37 matched /15 visits [1,0,0,14], residual0.00832106mag, one off-event; 23 shared AST IDs, identical15 blended IDs, all11 primary and1 secondary joint IDs shared. Co-occurring bright observation pair .0739858518 d apart. Does not meet recurring-secondary criterion.

ULENS-1072 secondary 35 G /50 AST /32 matched /23 visits [5,0,1,17], 4 off-event, span1831.83707961d, residual0.02743761mag; 26 AST IDs shared, identical17 blended IDs, all6 parent and7 secondary joint-positive FoVs in shared AST blend set. Two co-occurring bright visits .0739997978 and .0740284301d apart. Both component streams pass descriptive gate.

Final report wording reviewed: suitable as a source-specific catalogue-quality warning and a small enriched internally locked screen, not a decisive physical reclassification, true population rate, novel object or priority claim.
