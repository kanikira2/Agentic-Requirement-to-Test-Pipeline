#!/usr/bin/env bash
# Create the results files with osaudit provenance, commit them, and run the audit.
# Run from anywhere inside the repository:   bash scripts/make_results.sh
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

# 1. Install osaudit (only if it is not installed yet)
if ! command -v osaudit >/dev/null 2>&1; then
  if [ ! -x /tmp/osaudit/.venv/bin/osaudit ]; then
    echo "Installing osaudit..."
    command -v uv >/dev/null 2>&1 || pip install --quiet uv
    rm -rf /tmp/osaudit
    git clone --quiet https://github.com/ASSERT-KTH/osaudit.git /tmp/osaudit
    (cd /tmp/osaudit && uv venv --quiet --python 3.13 && uv pip install --quiet -e .)
  fi
  export PATH="/tmp/osaudit/.venv/bin:$PATH"
fi

# 2. osaudit only runs committed scripts, so the repository must be clean
if [ -n "$(git status --porcelain)" ]; then
  echo "You have uncommitted changes. Commit them first, then run this script again."
  git status --short
  exit 1
fi

# 3. Produce the results files (named after the paper's Table IV and Fig. 3)
mkdir -p results
osaudit run --input data/industrial_aggregates.csv -o results/table4_industrial_effort.json \
  -- python3 scripts/compute_metrics.py --json table4
osaudit run --input data/industrial_aggregates.csv -o results/fig3_break_even_sensitivity.json \
  -- python3 scripts/compute_metrics.py --json fig3

# 4. Commit the results
git add results
git commit --quiet -m "Add results with osaudit provenance"
echo "Results committed."

# 5. Audit. Success is [] and exit status 0.
echo "Running osaudit..."
osaudit --root . --json
echo "osaudit passed (exit status 0)."
