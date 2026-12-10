# Dayline A/B Comparison Sample

[中文](README_CN.md) | [Run the case](../README.md) | [Journey GIFs](index.html)

A reviewed public example of **20 synthetic Personas comparing two Dayline layouts**,
produced end-to-end with Genesia's native multi-turn tool-calling harness.
It contains 400 valid interview answers over 436 recorded steps with zero
failed actions and zero errors.

## Read the results

- [Native report](report.md) / [HTML report](report.html).
- [Standalone report](standalone-report.html), with one embedded complete journey.
- [All twenty journeys](index.html) / [P01 preview](journeys/p01-paired.gif).
- [Preference choices and reasons](preferences.json).

The native report is Genesia's English synthesis of the completed 20-Persona study.
Its HTML and standalone editions present the same findings, not additional analyses.

## What the sample shows

| Preference | Count |
|---|---:|
| Design A | 12 / 20 |
| Design B | 8 / 20 |
| No meaningful preference | 0 / 20 |
| Insufficient experience | 0 / 20 |

The central tradeoff is focused reading space versus a persistent board-level overview.
The report highlights expanding reading space in Design B without removing multi-item
visibility, clarifying correction and decline-reason paths in authorization views,
improving revision-feedback readability, and keeping Save note visible.
Preference counts do not establish causal superiority, adoption or real execution quality.

## Study provenance

| Item | Scope |
|---|---|
| Cohort | 20 fixed authorized synthetic Personas, shown as P01–P20 |
| Experience | A then B, isolated browser state, autonomous multi-turn paths |
| Interview | 20 questions in 8+8+4 batches, no follow-ups |
| Data | 20 valid responses, 400 answers, 436 steps; zero invalid/missing responses or failed actions |
| Analysis | All 400 eligible answers processed; 9 findings and 6 recommendations |

The [publication manifest](manifest.json) records the study date, source lineage,
artifact hashes and per-frame references. Full source records, internal deployment
configuration and raw model requests remain private.

**Version mapping:** Design A runs on route `/?design=b&research=1`; Design B runs
on route `/?design=d&research=1`. [Prototype provenance](prototype.json) identifies
the studied snapshot; runnable source is included in the [parent case](../README.md#run-the-bundled-case).

## Media and publication boundaries

Each GIF contains the participant's complete A-to-B journey rendered from clean
saved observation frames. Yellow rings mark recorded click targets, not pointer
motion. Playback uses two seconds per step and a four-second final hold, not actual
elapsed time. ADVANCE and STOP are study controls, not product features.

This sample excludes complete profiles, original Persona/session IDs, model requests,
full raw traces, private appendices, credentials and local paths. Synthetic product
fixtures and Persona-entered fictional task text remain visible in screenshots.

These are synthetic sessions, not human-participant research or a representative
population sample. Fixed order, carryover and unmatched self-chosen tasks limit
comparisons. Hashes establish file integrity, not the truth of every interpretation.

GitHub does not execute HTML. Download the sample to open its reports and gallery
locally. A new run follows the same workflow with your model and selected cohort;
it need not reproduce these exact answers or preference counts.
