#!/usr/bin/env python3
"""Recompute every derived number reported in the ARTP paper.

Inputs come from data/industrial_aggregates.csv (the three aggregate values
reported in the paper). All outputs are deterministic functions of those
inputs: Eqs. (1)-(4), Table IV, the break-even point, and the sensitivity
values discussed with Fig. 3.

Usage:
    python scripts/compute_metrics.py            # print results
    python scripts/compute_metrics.py --figures  # also write figures/ (needs matplotlib)
    python scripts/compute_metrics.py --json table4   # JSON results for Table IV
    python scripts/compute_metrics.py --json fig3     # JSON results for Fig. 3 / Eq. (4)
"""
import argparse
import csv
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def load_aggregates(path):
    with open(path, newline="", encoding="utf-8") as f:
        row = next(csv.DictReader(f))
    return int(row["N_test_cases"]), float(row["H_manual_hours"]), float(row["H_artp_hours"])


def derived(N, H_M, H_A):
    return {
        "hours_saved": H_M - H_A,
        "E_R_percent": (H_M - H_A) / H_M * 100,          # Eq. (1)
        "S_throughput_ratio": H_M / H_A,                   # Eq. (2)
        "P_M_cases_per_hour": N / H_M,                     # Eq. (3)
        "P_A_cases_per_hour": N / H_A,
        "t_M_min_per_case": 60 * H_M / N,
        "t_A_min_per_case": 60 * H_A / N,
        "r_break_even_min_per_case": 60 * (H_M - H_A) / N,  # Eq. (4)
    }


def sensitivity(N, H_M, H_A, r):
    """Adjusted ARTP hours if r minutes of review per case went unrecorded."""
    H_adj = H_A + N * r / 60
    return H_adj, (H_M - H_adj) / H_M * 100


def make_figures(N, H_M, H_A, d, outdir):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    os.makedirs(outdir, exist_ok=True)

    fig, ax = plt.subplots(figsize=(5, 3.5))
    bars = ax.bar(["Manual", "ARTP-assisted"], [H_M, H_A], color=["#7f7f7f", "#1f77b4"])
    for b, v in zip(bars, [H_M, H_A]):
        ax.text(b.get_x() + b.get_width() / 2, v, f"{v:g} h", ha="center", va="bottom")
    ax.set_ylabel("Reported effort (engineer-hours)")
    ax.set_title(f"Regression suite effort (N={N})")
    ax.text(0.98, 0.95,
            f"Reduction {d['E_R_percent']:.1f}%\nThroughput ratio {d['S_throughput_ratio']:.2f}x",
            transform=ax.transAxes, ha="right", va="top", fontsize=9)
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "fig2_effort.png"), dpi=200)
    plt.close(fig)

    rs = [i * 0.5 for i in range(0, 71)]
    red = [sensitivity(N, H_M, H_A, r)[1] for r in rs]
    fig, ax = plt.subplots(figsize=(5, 3.5))
    ax.plot(rs, red, color="#1f77b4")
    ax.axhline(0, color="black", linewidth=0.8)
    ax.axvline(d["r_break_even_min_per_case"], linestyle="--", color="#d62728")
    ax.text(d["r_break_even_min_per_case"], 50,
            f" break-even\n {d['r_break_even_min_per_case']:.2f} min/case", color="#d62728", fontsize=9)
    ax.set_xlabel("Hypothetical unrecorded review time r (min/case)")
    ax.set_ylabel("Adjusted effort reduction (%)")
    ax.set_title("Sensitivity to unrecorded review time")
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "fig3_sensitivity.png"), dpi=200)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=os.path.join(ROOT, "data", "industrial_aggregates.csv"))
    ap.add_argument("--figures", action="store_true")
    ap.add_argument("--json", choices=["table4", "fig3"],
                    help="print one results object as JSON (used with `osaudit run`)")
    a = ap.parse_args()

    N, H_M, H_A = load_aggregates(a.data)
    d = derived(N, H_M, H_A)

    if a.json == "table4":
        out = {"inputs": {"N_test_cases": N, "H_manual_hours": H_M, "H_artp_hours": H_A}}
        out["derived"] = {k: round(v, 2) for k, v in d.items()}
        print(json.dumps(out, indent=2))
        return
    if a.json == "fig3":
        rows = []
        for r in (5, 10, 20, 30):
            H_adj, red = sensitivity(N, H_M, H_A, r)
            rows.append({"r_min_per_case": r, "adjusted_artp_hours": round(H_adj, 2),
                         "adjusted_reduction_percent": round(red, 2)})
        print(json.dumps({"r_break_even_min_per_case": round(d["r_break_even_min_per_case"], 2),
                          "minutes_per_hour": 60, "sensitivity": rows}, indent=2))
        return

    print(f"Inputs: N={N}, H_M={H_M:g} h, H_A={H_A:g} h\n")
    print(f"Hours saved            : {d['hours_saved']:.0f} h")
    print(f"Effort reduction E_R   : {d['E_R_percent']:.1f} %")
    print(f"Throughput ratio S     : {d['S_throughput_ratio']:.2f} x")
    print(f"Throughput manual P_M  : {d['P_M_cases_per_hour']:.2f} cases/h")
    print(f"Throughput ARTP P_A    : {d['P_A_cases_per_hour']:.2f} cases/h")
    print(f"Time per case manual   : {d['t_M_min_per_case']:.2f} min")
    print(f"Time per case ARTP     : {d['t_A_min_per_case']:.2f} min")
    print(f"Break-even r           : {d['r_break_even_min_per_case']:.2f} min/case\n")
    print("Sensitivity (unrecorded review minutes per case):")
    for r in (5, 10, 20, 30):
        H_adj, red = sensitivity(N, H_M, H_A, r)
        print(f"  r={r:>2} min -> adjusted ARTP hours {H_adj:.2f}, reduction {red:.2f} %")

    if a.figures:
        out = os.path.join(ROOT, "figures")
        make_figures(N, H_M, H_A, d, out)
        print(f"\nFigures written to {out}")


if __name__ == "__main__":
    main()
