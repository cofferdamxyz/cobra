# AGENTS Instructions

## Scope

COBRA, Cofferdam Occupations Brazil: ESCO v1.2.1's occupations and skills with Brazilian Portuguese labels, as CSV files under `data/` mirroring ESCO's export, licensed CC BY 4.0. This repository is public and is read by outside people and their tools.

## Rules

- **Do not edit `data/`, `README.md`, `README.en.md`, `LICENSE`, `NOTICE` or `CHANGELOG.md` by hand.** They are written by the release builder in Cofferdam's private pipeline, which also scans every release. Change the pipeline, rebuild, review the diff here, commit here. A hand edit is overwritten by the next release.
- No label is ever edited by hand. A reported error is a correction for the pipeline and ships in the next version.
- No CBO title, synonym or description, no job ad and no model's raw answer may enter this repository. CBO 2002 appears only as codes (`cbo2002Code`) and their relation.
- The pattern, never the deployment: no cost, credit, internal host name, internal run or roadmap date in any file.
- `NOTICE` travels with the data: ESCO (European Commission), ISCO-08 (ILO) and IBGE's COD 2010 are credited in every release.
- Versions follow semantic versioning in `CHANGELOG.md`; a release is a tag `v<version>`.

## Git

Commit with `git commit -s`, and with a `Co-Authored-By: Claude <model> <noreply@anthropic.com>` trailer naming the model when an agent wrote the change.
