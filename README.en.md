# COBRA: Cofferdam Occupations Brazil

ESCO's occupations and skills in Brazilian Portuguese. Every concept is an ESCO v1.2.1 concept (its URI, its
ISCO-08 group and its relations), and the Brazilian Portuguese labels are written by Cofferdam.

Version 0.2.0 (2026-12-13). Licence CC BY 4.0 ([LICENSE](LICENSE)); credits in [NOTICE](NOTICE). Português:
[README.md](README.md).

This is not an official classification. The European Commission, the ILO, IBGE and Brazil's Ministry of Labour
and Employment have not reviewed or endorsed it.

## What is in it

| file | rows | what |
|---|---|---|
| `data/occupations_ptBR.csv` | 3,039 | ESCO's occupation columns, plus `preferredLabelPtBR`, `altLabelsPtBR`, `labelSourcePtBR`, `cbo2002Code`, `cbo2002Relation` |
| `data/skills_ptBR.csv` | 13,939 | ESCO's skill columns, plus the three PtBR columns |
| `data/labels_ptBR.csv` | 49,885 | one Brazilian label per row: concept, label, role, source, decision |
| `data/ISCOGroups_ptBR.csv` | | ISCO-08 groups, with IBGE's COD 2010 name as the Brazilian label |
| `data/skillGroups_ptBR.csv` | 640 | ESCO's skill groups, plus the three PtBR columns |
| `data/occupationSkillRelations_ptBR.csv`, `data/broaderRelations*_ptBR.csv`, `data/skillSkillRelations_ptBR.csv` | | ESCO's relations as they are, labels in Brazilian Portuguese |

ESCO's own columns (`preferredLabel`, `altLabels`, `description`, ...) keep ESCO's European Portuguese text.

## Coverage

- Occupations: 2,921 of 3,039 with a Brazilian preferred label (1,930 with the feminine
  form), 16,756 alternative labels; the other 118 keep ESCO's European Portuguese label,
  marked `esco-pt-PT`.
- Skills: 13,666 of 13,939 with a Brazilian preferred label, 13,022 alternative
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
   "Ajudante de ...", "Encarregado de ...", short forms, market terms); they go through the same checks, and a
   title stays when Qwen keeps it or, where Qwen would drop it, GPT Astra 6.3 keeps it (13,481 titles).
6. **Second attempt.** A concept with no agreed preferred label got a second request naming the labels not
   accepted, with the same checks and reviews (1,296 concepts gained a Brazilian label this way). The
   skill groups' names follow the same path, from ESCO's own text only, reviewed by GPT Astra 6.3.
7. **Fallback.** A concept with no agreed preferred label keeps ESCO's European Portuguese label, marked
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
case and accents folded): 3.3% of the Brazilian occupation labels are a CBO
title (5.2% of ESCO's European Portuguese labels),
82.4% of those of a CBO occupation in the same ISCO-08 unit group
(76.1% for ESCO's); 437 labels that are none of
ESCO's are CBO titles.

### As a search layer

COBRA's occupation labels were added to the index of Cofferdam's retriever (EmbeddingGemma 2 fine-tuned on ESCO),
beside ESCO's own labels, and tested on 395 current Brazilian job-ad titles (seen in at least
3 postings), searched with phrases taken from COBRA's labels and with the most posted titles, so
neither CBO nor COBRA chose the test's wording; the occupation each title names was chosen by three model families.
The right ISCO-08 unit group ranked first: 58.7% with ESCO's labels alone, 64.3% with COBRA's
(+5.6 points, 95% interval +0.8 to +10.6); with CBO's own titles added the same way,
62.3% (COBRA +2.0 points, -2.8 to +6.8).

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
  kept as the fallback, `:retry` the second attempt. The passes: `occupations`, `skills`, `feminine-forms`,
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

## How to cite

Cofferdam Inc. (2026). COBRA: Cofferdam Occupations Brazil, version 0.2.0. CC BY 4.0. Built on ESCO
v1.2.1 by the European Commission.
