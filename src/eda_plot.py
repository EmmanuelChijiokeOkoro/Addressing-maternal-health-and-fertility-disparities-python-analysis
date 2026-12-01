"""Exploratory charts for the Abuja maternal health policy paper (NDHS 2018 and 2023-24).

Run from anywhere:  python src/eda_plot.py
Charts are saved in the figures/ folder.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
DATA, FIGS = ROOT / "data", ROOT / "figures"
FIGS.mkdir(exist_ok=True)
NAVY, RUST, GREY = "#1f3a60", "#9a3412", "#9aa5b8"

compare = pd.read_csv(DATA / "ndhs_fct_nigeria_2018_2023.csv")
quint = pd.read_csv(DATA / "ndhs_wealth_quintile_2023_24.csv")
pop = pd.read_csv(DATA / "fct_area_council_population_2022.csv")

# 1. FCT vs Nigeria, NDHS 2023-24 (percentage indicators only)
pct = compare[compare["Indicator"].str.contains("%")].copy()
pct["Short"] = ["Modern FP", "Unmet need", "Skilled ANC", "4+ ANC", "Skilled birth", "Facility birth", "Postnatal check"]
x = range(len(pct))
fig, ax = plt.subplots(figsize=(8, 4))
ax.bar([i - 0.2 for i in x], pct["FCT_2023_24"], 0.4, color=NAVY, label="FCT-Abuja")
ax.bar([i + 0.2 for i in x], pct["Nigeria_2023_24"], 0.4, color=GREY, label="Nigeria")
for i, (a, b) in enumerate(zip(pct["FCT_2023_24"], pct["Nigeria_2023_24"])):
    ax.text(i - 0.2, a + 1, f"{a:.1f}", ha="center", fontsize=7)
    ax.text(i + 0.2, b + 1, f"{b:.1f}", ha="center", fontsize=7)
ax.set_xticks(list(x)); ax.set_xticklabels(pct["Short"], fontsize=8)
ax.set_ylabel("Per cent"); ax.set_ylim(0, 100); ax.legend(frameon=False)
ax.set_title("FCT-Abuja versus Nigeria, NDHS 2023-24")
fig.tight_layout(); fig.savefig(FIGS / "fct_vs_nigeria_2023_24.png", dpi=300); plt.close(fig)

# 2. Gradient by household wealth quintile
fig, ax = plt.subplots(figsize=(7, 4))
for col, label, colr, style in [("Skilled_ANC", "Skilled antenatal care", NAVY, "-o"),
                                ("Skilled_Birth_Attendance", "Skilled birth attendance", RUST, "-s"),
                                ("Modern_CPR_Married", "Modern contraceptive use (married)", "#2e7d32", "-^"),
                                ("Unmet_Need_Married", "Unmet need for FP (married)", "#555555", "--D")]:
    ax.plot(quint["Quintile"], quint[col], style, color=colr, label=label)
ax.set_ylabel("Per cent"); ax.set_xlabel("Household wealth quintile"); ax.set_ylim(0, 100)
ax.legend(frameon=False, fontsize=8); ax.grid(alpha=0.3)
ax.set_title("Maternal care and family planning by wealth, Nigeria, NDHS 2023-24")
fig.tight_layout(); fig.savefig(FIGS / "wealth_quintile_gradient.png", dpi=300); plt.close(fig)

# 3. Population by area council, 2022
pop = pop.sort_values("Population_2022_thousands")
fig, ax = plt.subplots(figsize=(6, 3.5))
colors = [NAVY if z == "Municipal core" else RUST for z in pop["Zone"]]
ax.barh(pop["Area_Council"], pop["Population_2022_thousands"], color=colors)
for i, v in enumerate(pop["Population_2022_thousands"]):
    ax.text(v + 15, i, f"{v:,}", va="center", fontsize=8)
ax.set_xlim(0, 1950)
ax.set_xlabel("Projected population, 2022 (thousands)")
ax.set_title("FCT residents by area council (core in blue, satellite in red)")
fig.tight_layout(); fig.savefig(FIGS / "area_council_population_2022.png", dpi=300); plt.close(fig)

print("Saved 3 charts in", FIGS)
