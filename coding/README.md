# Replacement coding

Two annotators, one an author of the paper and one not, labelled the 21 predefined replacement rules of the study in the context of their task, for privacy (improved: Y or N) and utility (P preserves, R reduces, B breaks).

- `codebook.md`: definitions, decision rules, procedure, and how the labels are used.
- `practice_items_blank.csv` and `worked_examples_key.md`: the eight worked examples from outside the study, labelled as practice before the main sheet.
- `labelling_sheet_blank.csv`: the sheet given to each annotator, one row per rule.
- `annotator_author.csv`, `annotator_non_author.csv`: the two completed sheets.

`analysis/analysis.py` reads the two completed sheets and writes `rq2_annotation_agreement.csv`, `rq2_replacement_rules.csv`, `rq2_acceptance_by_utility.csv`, `rq2_selectivity.csv` and `rq2_bulk_and_breaking.csv` to `results/tables/`.
