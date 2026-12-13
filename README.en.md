# COBRA: Cofferdam Occupations Brazil

<img src="assets/png/cobra-emblem.png" width="120" alt="COBRA logo: a green snake coiled like a C, smoking a pipe, on a yellow patch with a red border and a blue band reading COBRA">

ESCO's occupations and skills in Brazilian Portuguese. Every concept is an ESCO v1.2.1 concept (its URI, its
ISCO-08 group and its relations), and the Brazilian Portuguese labels are written by Cofferdam.

Version 0.3.0 (2026-12-13). Licence CC BY 4.0 ([LICENSE](LICENSE)); credits in [NOTICE](NOTICE). Português:
[README.md](README.md).

This is not an official classification. The European Commission, the ILO, IBGE and Brazil's Ministry of Labour
and Employment have not reviewed or endorsed it.

## Why COBRA

People who look for work or hire in Brazil write in Brazilian Portuguese, but the international standard of
occupations and skills does not speak it: the European Commission's ESCO has European Portuguese labels, and CBO
2002, Brazil's official classification, has its own structure, without ESCO's skills pillar. A Brazilian CV or job ad
had no open vocabulary to bring it to the standard the rest of the world uses.

COBRA is that vocabulary: ESCO's 3,039 occupations and 13,939 skills with labels in the Portuguese
Brazil writes, open under CC BY 4.0 for job boards, HR software, research and government. The name honours the
Brazilian Expeditionary Force, the FEB, whose smoking snake recalls that what people said was unlikely happened
([About the name](#about-the-name)).

## In Cofferdam

COBRA is the Brazilian vocabulary of Cofferdam's work engine. When someone describes their job or a skill in their
own words, in a CV or a job ad, the engine searches COBRA's labels beside ESCO's and reaches the ESCO occupation or
skill the phrase names. That is what matches a worker to jobs, and a company to people, by what they do rather than
by the words each one chose. Corrections people make in Cofferdam go through the same process and ship in the next
versions.

## What is in it

| file | rows | what |
|---|---|---|
| `data/occupations_ptBR.csv` | 3,039 | ESCO's occupation columns, plus `preferredLabelPtBR`, `altLabelsPtBR`, `labelSourcePtBR`, `cbo2002Code`, `cbo2002Relation` |
| `data/skills_ptBR.csv` | 13,939 | ESCO's skill columns, plus the three PtBR columns |
| `data/labels_ptBR.csv` | 45,057 | one Brazilian label per row: concept, label, role, source, decision |
| `data/ISCOGroups_ptBR.csv` | | ISCO-08 groups, with IBGE's COD 2010 name as the Brazilian label |
| `data/skillGroups_ptBR.csv` | 640 | ESCO's skill groups, plus the three PtBR columns |
| `data/occupationSkillRelations_ptBR.csv`, `data/broaderRelations*_ptBR.csv`, `data/skillSkillRelations_ptBR.csv` | | ESCO's relations as they are, labels in Brazilian Portuguese |

ESCO's own columns (`preferredLabel`, `altLabels`, `description`, ...) keep ESCO's European Portuguese text.

## Coverage

- Occupations: 2,920 of 3,039 with a Brazilian preferred label (1,942 with the feminine
  form), 11,917 alternative labels; the other 119 keep ESCO's European Portuguese label,
  marked `esco-pt-PT`.
- Skills: 13,666 of 13,939 with a Brazilian preferred label, 13,021 alternative
  labels; the other 273 keep ESCO's label.
- Skill groups: 634 of 640 with a Brazilian name; the other 6 keep ESCO's.
- 2,571 occupations carry a CBO 2002 code (the code only).

## How the labels were made

1. **Generated.** An open model (Gemma 4 26B-A4B) read each concept's own ESCO text (labels in English, Spanish
   and Portuguese, the English description, the ISCO-08 group, broader, narrower and neighbouring concepts) and,
   for occupations, IBGE's COD 2010 name of the unit group, and wrote a Brazilian preferred label, its feminine
   form and alternatives. It never saw a CBO title or a job ad.
2. **Checked.** A label is held when it is another concept's label in ESCO (any language), when two concepts claim
   it, when it is an ISCO-08 group title, when it joins two labels in one, when it shortens a gender form ("/a",
   "(a)"), or when the vector check (EmbeddingGemma 2) finds it far from its concept's description, nearer
   another concept's description or nearly equal to another concept's label, against bars set by ESCO's own labels.
3. **Reviewed.** Occupation labels that pass the checks are reviewed by GPT Astra 6.3; skill labels by an open
   model (Qwen3 32B), with GPT Astra 6.3 deciding where the checks and Qwen disagree. A label is kept only when the
   checks and the review agree (`decidedBy` says how).
4. **Formal register.** Preferred labels use a formal register: Portuguese words, or loanwords Brazilian
   Portuguese writes as its own (manicure, marketing, software). Where a preferred label was untranslated market
   jargon, a formal title takes its place and the market term stays as an alternative (107 concepts;
   for example "Instalador de sistemas de chuveiros automáticos de incêndio", with "Instalador de sprinklers" as an
   alternative). In job postings in Brazil the
   formal title is the more frequent in four of six pairs measured.
5. **More titles.** Job ads and CVs in Brazil name an occupation in more ways than the first pass wrote. A second
   pass showed the generator the titles already listed and asked for others ads and CVs use ("Auxiliar de ...",
   "Ajudante de ...", "Encarregado de ...", short forms, market terms); they go through the same checks, an open
   model (Qwen3 32B) and a strict formal review by GPT Astra 6.3, which decides every title it read
   (8,560 titles).
6. **Second attempt.** A concept with no agreed preferred label got a second request naming the labels not
   accepted, with the same checks and reviews (1,264 concepts gained a Brazilian label this way). The
   skill groups' names follow the same path, from ESCO's own text only, reviewed by GPT Astra 6.3.
7. **Market titles.** Titles current Brazilian job ads use (seen in at least three postings) became alternative
   labels where three model families named the same ESCO occupation, the checks passed, a rule-based clean-up
   (case, unknown words, missing prepositions) accepted them and a strict formal review by GPT Astra 6.3 kept them
   (59 titles; `job-ad-titles`). Only the title goes in, never an ad's text, employer, place or link, and none of the test's
   titles below is among them.
8. **Fallback.** A concept with no agreed preferred label keeps ESCO's European Portuguese label, marked
   `esco-pt-PT`, never a guessed one.

## Quality

A stratified sample of 400 labels of the working version was read by Cofferdam's team, under a strict formal
register (standard technical acronyms allowed):

| labels | rows | right | unsure | wrong | wrong, 95% interval |
|---|---|---|---|---|---|
| all Brazilian labels | 360 | 308 | 23 | 29 | 5.7% – 11.3% |
| ESCO's European Portuguese (fallback) | 40 | 14 | 10 | 16 | 26.4% – 55.4% |
| occupation, preferred | 120 | 102 | 10 | 8 | 3.4% – 12.6% |
| occupation, alternative | 60 | 55 | 2 | 3 | 1.7% – 13.7% |
| skill, preferred | 120 | 109 | 6 | 5 | 1.8% – 9.4% |
| skill, alternative | 60 | 42 | 5 | 13 | 13.1% – 33.6% |

A second, independent read of the same 400 rows (Claude Fable 5.2) agrees on 383 of them and
finds 16 of 360 Brazilian labels wrong under common Brazilian usage, against
the team's 29 under the formal register: 4% to 8% wrong, by register. The sample predates two
fixes (double labels held, formal titles) and 0.2.0's additions (more titles, second attempts, skill groups),
which no human read has reviewed yet.

Measured against Brazil's CBO 2002 titles as an outside reference (the generator never saw one; exact match with
case and accents folded): 3.9% of the Brazilian occupation labels are a CBO
title (5.2% of ESCO's European Portuguese labels),
83.8% of those of a CBO occupation in the same ISCO-08 unit group
(76.1% for ESCO's); 381 labels that are none of
ESCO's are CBO titles.

A second sample, of 300 labels added in versions 0.2.0 and 0.3.0, was read by the same team under the same strict
formal register:

| addition | rows | right | unsure | wrong | wrong, 95% interval |
|---|---|---|---|---|---|
| more occupation titles | 60 | 42 | 11 | 7 | 5.8% to 22.2% |
| market titles | 60 | 23 | 9 | 28 | 34.6% to 59.1% |
| second attempt, occupations | 60 | 43 | 8 | 9 | 8.1% to 26.1% |
| second attempt, skills | 60 | 45 | 11 | 4 | 2.6% to 15.9% |
| skill groups | 60 | 54 | 3 | 3 | 1.7% to 13.7% |

Labels the team found wrong or unsure were corrected to the formal label it gave, or removed (source
`team-review`); market titles then went through a rule-based clean-up (case, unknown words, missing prepositions)
and a strict formal review by GPT Astra 6.3, and the more titles that only Qwen had kept were reviewed again by
GPT Astra 6.3.

### As a search layer

COBRA's occupation labels were added to the index of Cofferdam's retriever (EmbeddingGemma 2 fine-tuned on ESCO),
beside ESCO's own labels, and tested on 395 current Brazilian job-ad titles (seen in at least
3 postings), searched with phrases taken from COBRA's labels and with the most posted titles, so
neither CBO nor COBRA chose the test's wording; the occupation each title names was chosen by three model families.
The right ISCO-08 unit group ranked first: 58.7% with ESCO's labels alone, 65.1% with COBRA's
(+6.3 points, 95% interval +1.5 to +11.1); with CBO's own titles added the same way,
62.3% (COBRA +2.8 points, -1.8 to +7.3). 121 of the 395 titles are, word for word, one of COBRA's labels (CBO's titles: 111), partly because the searches started from COBRA's labels; on the other 274, COBRA's gain is +1.8 points (-4.0 to +7.7).

## Columns added

- `preferredLabelPtBR`: the Brazilian preferred label; for an occupation "masculine/feminine" when they differ,
  as ESCO writes its Portuguese labels.
- `altLabelsPtBR`: Brazilian alternative labels, one per line; the preferred label's two gender forms also stand
  here, as in ESCO.
- `labelSourcePtBR`: where the preferred label comes from: `cofferdam-generated:<pass>`, `esco-pt-PT` or
  `ibge-cod-2010`.
- `cbo2002Code`, `cbo2002Relation`: the occupation's CBO 2002 code and how it was linked: `agreed` (the models
  agreed with the evidence), `chosen` (a majority of three model families chose it), `evidence` (evidence alone).
  No CBO title, synonym or description is included.
- In `labels_ptBR.csv`, `role` is `preferred`, `feminine` or `alternative`; `decidedBy` says who agreed:
  `gates+astra`, `gates+qwen` or `astra`, with `:promoted` when a kept alternative took the preferred place,
  `:formal` for a formal title and `:register` for the market term it replaced; `fallback` marks ESCO's label
  kept as the fallback, `:retry` the second attempt, `panel:3of3+astra` a market title, `team-review` a correction
  by the reviewing team. The passes: `occupations`, `skills`, `feminine-forms`,
  `formal-titles`, `more-titles`, `occupations-retry`, `skills-retry`, `skill-groups` and `earlier-run` (an
  earlier run of the same generator). Skill groups have `conceptType` `skillgroup`.

## Known limits

- Descriptions and definitions keep ESCO's European Portuguese text; only the names are Brazilian.
- Where ESCO classifies a concept its own way, the dataset follows ESCO (for example, "metrologist" sits in ISCO-08
  group 2112, meteorologists).
- Skill alternative labels are wrong more often than preferred ones (see the table).

## Corrections

Found an error? Open an issue with the concept's URI and the label. No label is edited by hand: corrections go
through the process and ship in the next version ([CHANGELOG.md](CHANGELOG.md)).

## About the name

COBRA honours the Brazilian Expeditionary Force (FEB). In 1943 Brazilians said a snake would sooner smoke a pipe
than the FEB go to war; the FEB went, and its soldiers, the *pracinhas*, took the smoking snake as their symbol and
"A cobra vai fumar!" ("The snake will smoke!") as their motto. The logo takes the colours and the smoking snake of
the FEB's patch in recognition of the pracinhas. It is not the military insignia and has no tie to the Brazilian
Army. The files and how to use them are in [assets](assets/README.md).

## How to cite

Cofferdam Inc. (2026). COBRA: Cofferdam Occupations Brazil, version 0.3.0. CC BY 4.0. Built on ESCO
v1.2.1 by the European Commission.
