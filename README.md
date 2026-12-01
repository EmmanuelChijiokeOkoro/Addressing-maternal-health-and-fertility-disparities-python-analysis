# Abuja Maternal Health Policy – Python Analysis
A data-driven look at maternal health and fertility gaps between Abuja's municipal core (AMAC) and the five satellite area councils (Abaji, Bwari, Gwagwalada, Kuje, Kwali). It uses real survey data from the Nigeria Demographic and Health Survey (NDHS 2018 and 2023-24), plus 2022 population projections for each area council.

This repository supports the policy paper:

**"Addressing Maternal Health and Fertility Disparities Between Abuja's Municipal Core and Satellite Area Councils"**
by Okoro Emmanuel Chijioke (see `report/`).

---

## Quick Start

```bash
git clone https://github.com/EmmanuelChijiokeOkoro/Addressing-maternal-health-and-fertility-disparities-python-analysis.git
cd Abuja-maternal-health-policy-python-analysis

# Create virtual environment
python3 -m venv venv
source venv/bin/activate   # Linux/Mac
# OR: venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Launch Jupyter
jupyter notebook notebooks/analysis.ipynb
```

You can also run the scripts directly:

```bash
python src/eda_plot.py          # saves charts to figures/
python src/regression_model.py  # saves report/abuja_regression_summary.txt
```

## Repository structure

| Folder / file | What it holds |
|---|---|
| `data/` | NDHS indicators for FCT and Nigeria, NDHS results by wealth quintile, area council population, summary statistics and correlation tables. `data/SOURCES.md` lists the source of every number. |
| `notebooks/analysis.ipynb` | Main analysis: FCT vs Nigeria, wealth gradient, regression, bounding test, insurance coverage and cost estimate |
| `Python-quantitative-analysis.ipynb` | Change in FCT and Nigeria indicators between NDHS 2018 and 2023-24 |
| `src/eda_plot.py` | Makes the exploratory charts |
| `src/regression_model.py` | OLS regressions with robust (HC3) standard errors |
| `figures/` | All charts |
| `report/` | The policy paper (.docx) and the regression summary |

## Key findings

- The FCT does far better than Nigeria on maternal care. Skilled birth attendance is 82.4% in the FCT against 45.7% nationally, and facility delivery is 81.3% against 43.3%.
- Family planning is the weak point. Unmet need among married women is 26.5% in the FCT, higher than the national 21.0%. Modern contraceptive use did not rise between surveys (20% to 19.3%).
- Across wealth groups, skilled birth attendance rises by about 20 points per quintile (p < 0.001), but unmet need stays flat (p = 0.75). Poorer women want family planning as much as richer women, but cost and access stop them.
- 44.8% of FCT residents live in the satellite councils. A bounding test shows the AMAC-satellite gap in skilled birth attendance can be at most about 39 points.
- Free health insurance (FHIS) enrollment covers at most 10-12% of yearly births. Enrolling women for all satellite-council births would cost about N0.9-1.0 billion per year.

## Limitation

The NDHS does not publish results by area council. National gaps by household wealth are used as a guide to likely gaps between AMAC and the poorer, more rural satellite councils. The wealth regressions use only five data points, so they describe a pattern, not cause and effect.

## Data sources

- Federal Ministry of Health and Social Welfare, NPC & ICF (2024). *Nigeria DHS 2023-24: Key Indicators Report.* https://dhsprogram.com/pubs/pdf/PR157/PR157.pdf
- NPC & ICF (2019). *2018 Nigeria DHS Key Findings.* https://dhsprogram.com/pubs/pdf/SR264/SR264.pdf
- City Population (2022). *Federal Capital Territory (Nigeria): Administrative division.* https://citypopulation.de/en/nigeria/admin/NGA015__federal_capital_territory

## License

MIT. See `LICENSE`.
