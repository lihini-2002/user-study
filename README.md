# Artifact for "The Assistant Is a Recipient Too: How People Understand, Follow and Accept Disclosure-Time Privacy Assistance"

Anonymous artifact for review. It contains the study materials, the replacement coding, the analysis code, and the aggregate results behind every table and figure of the paper.

## Contents

| Folder | What it holds |
| --- | --- |
| `materials/` | The full survey instrument, including the three persona and task scripts, the guide shown before the tasks, and the disclosure text. |
| `coding/` | Codebook, practice items, blank sheet and the two annotators' sheets for the replacement coding. |
| `analysis/` | `data.py` (loading), `analysis.py` (all tables and tests), `figures.py` (the bar graphs, in the style of the paper's introductory figure; needs `pdflatex` for the exact font), pinned `requirements.txt`, and `DATA_FORMAT.md`. |
| `results/` | `RESULTS.md` (readable summary), `tables/` (one CSV per analysis), `figures/` (PDF and PNG; the branching figure `fig_expectation_comfort_tree` as PDF with its TikZ source, built with `standalone.tex` and `style.tex`). |

## What is not included, and why

Participant-level survey responses and interaction logs are not released. The logs contain the text participants typed, and the consent form permits sharing participant-level data only with approved researchers. The analysis code therefore cannot be rerun from this repository alone; it is provided so that every reported number can be traced to the computation that produced it, and `analysis/DATA_FORMAT.md` documents the inputs. Links to the study websites and to the extension, and the consent page, are removed for anonymous review.

## Where each result in the paper comes from

| Paper | File in `results/tables/` |
| --- | --- |
| Section 4.4, sample description | `sample.csv`, `survey_items.csv` (baseline concern items) |
| Table 5, replacement rules and annotator labels | `rq2_replacement_rules.csv`, `rq2_annotation_agreement.csv` |
| Table 6, scales | `rq4_scale_reliability.csv` |
| Table 7 and Section 5.1 (RQ1) | `rq1_comprehension_by_exposure.csv`, `rq1_comprehension.csv`, `rq1_selfreport_vs_exposure.csv` |
| Figure 4, outcomes of suggestions | `rq2_outcomes.csv`, `rq2_by_destination.csv` |
| Figure 5, stated and logged control | `rq2_behaviour_types.csv`, `rq2_stated_vs_enacted.csv`, `rq2_override_reasons.csv` |
| Appendix table, acceptance by utility label under each labelling and exclusion | `rq2_acceptance_by_utility.csv` |
| Section 5.2, figure of how the 41 requests that displayed both kinds of replacement ended, overall and for the health query (`figures/fig_both_kinds_requests`) | `rq2_both_kinds_requests.csv` |
| Outcomes of displayed suggestions by utility label | `rq2_outcomes_by_utility.csv` |
| Table 9 and Section 5.2, acceptance at the request and participant levels, with and without bulk acceptance | `rq2_selectivity.csv`, `rq2_bulk_and_breaking.csv` |
| Section 5.2, acceptance by destination for requests where the explanation panel was opened | `rq2_by_destination_and_panel.csv` |
| Section 5.2, undecided suggestions and ways of exercising control other than Dismiss | `rq2_other_control.csv` |
| Figure 6 and Section 5.3 (RQ3) | `survey_items.csv`, `rq3_comfort_paired.csv`, `rq3_necessity_and_prior_transmission.csv` |
| Section 5.3, expectation about processing by comfort with text being sent, and the branching figure (`figures/fig_expectation_comfort_tree`) | `rq3_expectation_by_comfort.csv` |
| Section 5.3, what reached the assistant: requests without an accepted suggestion, first transmissions of each content item, repeated transmissions | `rq3_transmission_requests.csv`, `rq3_transmission_summary.csv` |
| Planned tests (Sections 5.1 and 5.4) | `planned_tests.csv` |
| Section 5.4 (RQ4): correlates of adoption intent, the regression, and willingness by comfort with backend transmission. Data-practice comfort is the four comfort ratings | `rq4_adoption_correlates.csv`, `rq4_adoption_regression.csv`, `rq4_willing_by_backend_comfort.csv` |
| Appendix, comfort-adoption association under different compositions of the comfort scale, and the regression with the six-item scale | `rq4_comfort_scale_sensitivity.csv`, `rq4_adoption_regression_six_item.csv` |
| Table 10 and Section 5.5, requesters and non-requesters | `appendix_survey_by_group.csv` |

## Running the code (with access to the data)

```
pip install -r analysis/requirements.txt        # Python 3.13
python3 analysis/analysis.py <data_root> <output_dir>
python3 analysis/figures.py <output_dir>
```

`analysis.py` writes participant-level working files to `<output_dir>/private/` for `figures.py`; that folder must not be shared. The random seed is fixed (20261111) and all intervals use 10,000 resamples of whole participants.

## Licence

Study materials and results: CC BY 4.0. Code: MIT.
