# Replication Package: Agentic Requirement-to-Test Pipeline (ARTP)

Companion material for *Agentic Requirement-to-Test Pipeline: A Human-Governed Multi-Agent Framework and Industrial Effort Study* by Kiran Paul Kanikaram (Independent Researcher).

## What this package lets you do

1. **Reproduce every derived number in the paper** from the three reported aggregate values: Eqs. (1)–(4), Table IV, the break-even point and the sensitivity values. It also regenerates Figs. 2 and 3.
2. **Run a prospective replication** of the study using the evidence-bundle schema, the per-case logging template and the protocol.

## What is not included, and why

The industrial study was carried out on a proprietary insurance regression suite. The requirements, test cases, prompts, model outputs and reviewer records are confidential and cannot be released. The study record itself contains only aggregate effort (500 manual hours and 30 ARTP-assisted hours for 938 accepted test cases). It has no per-case timestamps or reviewer identities, so no per-case data exists to share. The paper's limitations section discusses this.

## Contents

| Path | Description |
|---|---|
| `data/industrial_aggregates.csv` | The three aggregate values reported in the paper |
| `scripts/compute_metrics.py` | Recomputes all derived metrics; `--figures` regenerates Figs. 2–3 |
| `expected_output.txt` | Output the script should print |
| `results/table4_industrial_effort.json` | Table IV and Eqs. (1)–(4) values, with osaudit provenance |
| `results/fig3_break_even_sensitivity.json` | Break-even point and Fig. 3 sensitivity values, with osaudit provenance |
| `scripts/make_results.sh` | Regenerates both results files through osaudit and runs the audit |
| `osaudit.toml` | osaudit configuration: paper, results, and the non-empirical numbers it allows |
| `paper/ARTP_paper.pdf` | The paper as submitted to arXiv |
| `figures/` | Figures produced by the script |
| `schema/evidence_bundle.schema.json` | JSON Schema for the inter-agent evidence bundle (Section III-A) |
| `templates/per_case_log_template.csv` | One-row-per-test-case logging template for replications |
| `protocol/replication_protocol.md` | Crossover design, measures (Table III), analysis and reporting |

## Quick start

```bash
python3 scripts/compute_metrics.py             # Python 3.8+, standard library only
python3 scripts/compute_metrics.py --figures   # also needs matplotlib
```

Compare your output with `expected_output.txt`. To test other effort values, edit `data/industrial_aggregates.csv`.

## Open-science audit (osaudit)

Every empirical number in the paper traces to a committed results file. To regenerate the results with their provenance and run the audit in one command:

```bash
bash scripts/make_results.sh
```

The script installs [osaudit](https://github.com/ASSERT-KTH/osaudit) if needed, writes `results/*.json`, commits them and runs `osaudit --root . --json`. Success prints `[]` and exits with status 0. The `[[numbers.allow]]` entries in `osaudit.toml` cover numbers that are not results of this study: equation and agent numbers, a figure cited from prior work, and bibliographic years, volumes and identifiers. Each entry gives its reason and is scoped to one page.

## Citation

If you use this package, please cite the paper and the earlier conference version:

K. P. Kanikaram, "Agentic Requirement-to-Test Pipeline: Automating Test Generation via Language Models," in *Proc. 10th Int. Conf. I-SMAC*, 2026. doi:10.1109/I-SMAC70384.2026.11747568.

## License

Code: MIT License (see `LICENSE`). Documentation, schema and templates: CC BY 4.0.

## Contact

Kiran Paul Kanikaram — kanikira2@gmail.com
