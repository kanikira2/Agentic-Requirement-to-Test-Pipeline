# Prospective Replication Protocol

This protocol turns Sections IV-D, VI-C and VII-B of the paper into steps that another team can follow. It is a plan for future studies, not a record of what was done in the industrial case.

## 1. Design

- **Crossover:** split requirement sets at random into manual-first and ARTP-first groups.
- **Deduplicate before allocation** so that both workflows start from the same obligations.
- **Blinding:** reviewers score accepted tests without knowing which workflow produced them.
- **Stratification:** record domain, complexity, safety/regulatory risk and input quality for each requirement set.
- **Pre-registration:** register hypotheses and the analysis plan before collecting data.

## 2. Measures (paper Table III)

| Measure | Operational definition | Evidence source |
|---|---|---|
| Trace completeness | Accepted requirements with one or more accepted test links | Trace matrix |
| Correctness | Cases whose expected result matches approved business rules | Blinded domain review |
| Boundary/negative coverage | Applicable boundaries and failure paths represented | Requirement rubric |
| Duplicate rate | Semantically redundant candidates / generated candidates | Validator log |
| Review burden | Human review, edit and clarification minutes per accepted case | Event timestamps |
| Executability | Accepted cases runnable without blocking repair | Execution log |
| Defect yield | Unique confirmed defects found per execution hour | Defect system |

Log one row per test case using `templates/per_case_log_template.csv`, and one evidence bundle per requirement using `schema/evidence_bundle.schema.json`.

## 3. Effort decomposition

Record these separately rather than as one total: drafting, clarification, review, rework, model latency and inference cost. The original study had only aggregate hours, and this is the main gap to close.

## 4. Analysis

- Report the micro-average across cases and the macro-average across projects.
- Report medians, dispersion, effect sizes and confidence intervals.
- Stratify results by risk level and requirement type. An aggregate pass rate can hide failures in a small but critical class.
- Recompute the break-even review time (Eq. 4) using measured review minutes.

## 5. What to report about the model

Report model name and version, inference parameters (for example, temperature), prompt versions, the retrieval corpus version and the regeneration bound k.

## 6. Acceptance thresholds before production (Section VII-C)

- 100% source identification
- No unresolved high-risk ambiguities
- Full requirement-to-test linkage for in-scope obligations
- No schema failures in accepted data
- A controlled duplicate rate
- Reviewer agreement above a pre-set level
