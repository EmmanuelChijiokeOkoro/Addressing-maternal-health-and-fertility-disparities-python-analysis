# Addressing Maternal Health and Fertility Disparities Between Abuja's Municipal Core and Satellite Area Councils

**Author:** Okoro Emmanuel Chijioke, Population and Development, HSE University Moscow
**Type:** Policy paper with reproducible Python analysis (November 2026)

---

## Overview

On average, FCT-Abuja does much better than the rest of Nigeria on maternal health. This project asks whether that average hides gaps between the **Abuja Municipal Area Council (AMAC)** and the five **satellite area councils**: Abaji, Bwari, Gwagwalada, Kuje and Kwali.

The analysis uses the **Nigeria Demographic and Health Survey (NDHS) 2018 and 2023-24**, 2022 population projections for the FCT, and published data on the FCT Health Insurance Scheme (FHIS). It ends with a recommended policy option for the FCT Administration.

## Research questions

1. How does the FCT compare with Nigeria on fertility, family planning and maternal care?
2. How did fertility and contraceptive use change between 2018 and 2023-24?
3. What do national gaps by household wealth suggest about likely gaps between AMAC and the satellite councils?
4. Which policy option would best reduce these gaps?

## Data

| File | Contents | Source |
|------|----------|--------|
| `data/ndhs_fct_nigeria_2018_2023.csv` | FCT and Nigeria indicators, 2018 and 2023-24 | NPC & ICF (2019); FMoHSW et al. (2024) |
| `data/ndhs_wealth_quintile_2023_24.csv` | Maternal care and family planning by wealth quintile, Nigeria | FMoHSW et al. (2024, Tables 8, 9, 12) |
| `data/fct_area_council_population_2022.csv` | 2022 population projections for the six area councils | City Population (2022), projections from the 2006 census, rounded to thousands |

Full source details, including report table numbers, are in [`data/SOURCES.md`](data/SOURCES.md).

**Indicators:** total fertility rate; modern contraceptive use and unmet need for family planning (married women); skilled antenatal care (ANC) and four or more ANC visits; skilled birth attendance, facility delivery and postnatal check within two days (women with a recent birth).

## Repository structure

```
├── data/        Input datasets (CSV)
├── notebooks/   Jupyter notebooks with the analysis
├── figures/     Charts produced by the notebooks
├── report/      Policy paper
├── src/         eda_plot.py (recreates the charts); regression_model.py (runs the wealth regressions)
├── requirements.txt
├── CITATION.cff
└── LICENSE
```

## Method

1. **FCT vs Nigeria comparison.** Computed the change between surveys and the 2023-24 gap (FCT minus Nigeria) for each indicator.
2. **Wealth gradient as a proxy.** The NDHS does not report results by area council, so national gaps by wealth quintile are used as a guide to likely gaps between AMAC and the poorer, more rural satellite councils.
3. **Wealth regressions.** Simple OLS regressions of each indicator on wealth quintile rank (1 = poorest, 5 = richest), with heteroscedasticity-robust (HC3) standard errors, to measure how steeply each outcome rises with wealth. With only five quintile averages, these are used descriptively.
4. **Bounding test.** Treated the FCT skilled birth attendance rate as a population-weighted average of AMAC (55.2% of residents) and the satellite councils (44.8%) to find the largest gap that is mathematically possible.
5. **Insurance coverage estimate.** Compared free FHIS enrolment with the estimated number of births per year in the FCT.
6. **Multi-criteria analysis.** Rated three policy options on effectiveness (35%), feasibility (25%), cost (15%) and equity (25%).

## Key results

### FCT-Abuja vs Nigeria, NDHS 2018 and 2023-24

| Indicator | Nigeria 2018 | Nigeria 2023-24 | FCT 2018 | FCT 2023-24 | FCT minus Nigeria |
|---|---|---|---|---|---|
| Total fertility rate (births per woman) | 5.3 | 4.8 | 4.3 | 3.2 | -1.6 |
| Modern contraceptive use, married women (%) | 12.0 | 15.3 | 20.0 | 19.3 | +4.0 |
| Unmet need, married women (%) | 19.0 | 21.0 | n/a | 26.5 | +5.5 |
| Skilled antenatal care (%) | 67.0 | 62.5 | n/a | 91.8 | +29.3 |
| Four or more ANC visits (%) | 57.0 | 52.4 | n/a | 79.9 | +27.5 |
| Skilled birth attendance (%) | 43.0 | 45.7 | n/a | 82.4 | +36.7 |
| Facility delivery (%) | 39.0 | 43.3 | n/a | 81.3 | +38.0 |
| Postnatal check for mother within 2 days (%) | 42.0 | 42.8 | n/a | 82.3 | +39.5 |

![Fertility and contraceptive use, FCT-Abuja vs Nigeria, 2018 and 2023-24](figures/fct_nigeria_trend_2018_2023.png)

![FCT-Abuja vs Nigeria on maternal care and family planning, NDHS 2023-24](figures/fct_vs_nigeria_2023_24.png)

![Population by area council, 2022: AMAC vs the five satellite councils](figures/area_council_population_2022.png)

### Maternal care and family planning by household wealth, Nigeria, NDHS 2023-24

![Maternal care and family planning by wealth quintile](figures/wealth_quintile_gradient.png)

![Skilled birth attendance vs wealth quintile, with fitted regression line](figures/sba_vs_wealth_regression.png)

**Regression of each indicator on wealth quintile rank (OLS, HC3 robust standard errors, n = 5)**

| Outcome | Change per quintile (percentage points) | p-value | R² |
|---|---|---|---|
| Skilled antenatal care | +14.87 | < 0.001 | 0.995 |
| Skilled birth attendance | +19.75 | < 0.001 | 0.980 |
| Modern contraceptive use, married women | +5.91 | < 0.001 | 0.979 |
| Unmet need for family planning, married women | −0.51 | 0.754 | 0.109 |

Moving up one wealth quintile is linked with about 15 percentage points more skilled antenatal care, 20 points more skilled birth attendance and 6 points more modern contraceptive use. Unmet need shows no link with wealth. Service use rises steeply with wealth while the need for family planning stays about the same, which suggests that cost and distance, not different preferences, drive the gaps. Because the models use only five quintile averages, they describe group patterns, not individual behaviour.

### Main findings

- **Maternal care is strong at the FCT level.** 91.8% of recent mothers received skilled ANC and 81.3% gave birth in a facility, nearly double the national rate (43.3%).
- **Fertility fell faster in the FCT.** The total fertility rate dropped from 4.3 to 3.2 (vs 5.3 to 4.8 nationally), lower than every state except Rivers, Cross River and Ondo.
- **Family planning has stalled.** Modern contraceptive use among married women stayed at about 20% (20.0% to 19.3%), and unmet need is 26.5%, above the national 21.0% and the fifth-highest of 37 subnational units.
- **Service use rises steeply with wealth, but need does not.** Nationally, skilled birth attendance rises from 16.2% in the poorest quintile to 91.7% in the richest (about +20 points per quintile, p < 0.001), and modern contraceptive use from 5.1% to 27.2%. Unmet need is similar across quintiles (20.5% vs 17.2%; −0.51 points per quintile, p = 0.754), which points to barriers (cost, distance, supply) rather than different preferences.
- **The FCT average hides inequality.** About 45% of FCT residents live in the five poorer, more rural satellite councils, so their coverage is likely below the FCT average.
- **Bounding test.** Even if every AMAC birth had a skilled attendant, the satellite councils would need at least about 61% skilled attendance, so the AMAC-satellite gap can be at most about 39 percentage points.
- **Financial protection is thin.** About 10,065 vulnerable residents enrolled free in the FHIS in its first year, which equals at most 10-12% of the FCT's estimated 86,000-101,000 births per year.

## Policy options and recommendation

| Option | Effectiveness | Feasibility | Cost | Equity | Weighted score |
|---|---|---|---|---|---|
| A: Status quo plus mass media | 2 | 5 | 5 | 2 | 3.20 |
| B: PHC infrastructure overhaul | 4 | 1 | 1 | 3 | 2.55 |
| **C: Active FHIS enrolment plus mobile outreach** | **4** | **4** | **4** | **5** | **4.25** |

*Scale 1 to 5 (for cost, 5 = lowest cost). With equal weights the ranking stays the same (A 3.50, B 2.25, C 4.25).*

**Recommended: Option C.** Community health extension workers (CHEWs) enrol pregnant women, especially from the poorest households, in the free FHIS Equity Plan. Mobile clinics provide family planning where there is no functioning PHC, and a ring-fenced 1% budget line, in line with Nigeria's FP2030 commitment, covers supplies. Covering an estimated 40,000-45,000 births a year in the satellite councils at the N22,500 premium would cost about **N0.9-1.0 billion per year**. This is an upper estimate, because BHCPF capitation already covers part of it. Roll-out would start in Kwali, Abaji and Kuje, then move to Bwari and Gwagwalada.

## How to run the quantitative Python analysis

These steps are for Windows. They take about 10 minutes the first time.

### Step 1: Install Python
Install **Python 3.14 (64-bit)**. The easiest way is the **Python Install Manager** from the Microsoft Store. After installing it, open Command Prompt and run:
```
py install 3.14
```
Check that it worked:
```
py --version
```

### Step 2: Get the project files
On this GitHub page, click the green **Code** button, then **Download ZIP**, and extract the ZIP. Or, if you use Git:
```
git clone https://github.com/EmmanuelChijiokeOkoro/Addressing-maternal-health-and-fertility-disparities-python-analysis.git
```

### Step 3: Open Command Prompt in the project folder
Open the extracted folder in File Explorer (the one that contains `data`, `notebooks` and `requirements.txt`). Click the address bar, type `cmd` and press **Enter**.

### Step 4: Install the required packages
```
py -m pip install -r requirements.txt
```
This installs pandas, numpy, matplotlib, statsmodels and JupyterLab. If `requirements.txt` is missing, run:
```
py -m pip install pandas numpy matplotlib statsmodels jupyterlab
```

### Step 5: Start Jupyter
```
py -m jupyterlab
```
Your browser opens JupyterLab. Keep the Command Prompt window open while you work.

### Step 6: Run the notebook
1. In the file panel on the left, open the **notebooks** folder and double-click **analysis.ipynb**.
2. Click **Kernel → Restart Kernel and Run All Cells**, then **Restart**.

Always run the notebook **from the top**. The first cell imports the packages and loads the data, and every later cell depends on it. Running a cell on its own first gives errors such as `NameError: name 'compare' is not defined`.

### What you should see
| Section | Output |
|---|---|
| FCT vs Nigeria | Table 1 with changes between surveys and the FCT minus Nigeria gap |
| Trends | Fertility and contraceptive use chart, 2018 vs 2023-24 |
| Wealth gradient | Figure 1 and the OLS regression table (change per quintile, p-value, R²) |
| FCT vs Nigeria and population | Figure 2 with the AMAC vs satellite council split |
| Bounding test and costs | Largest possible AMAC-satellite gap; births per year; FHIS coverage and enrolment cost |
| Summary of findings | Main results, policy implication and limitations |

Charts are saved automatically to the `figures/` folder.

### Common problems
| Error | Fix |
|---|---|
| `ModuleNotFoundError: No module named 'statsmodels'` (or another package) | Run `py -m pip install statsmodels` (use the name in the error), then restart the kernel |
| `NameError: name '...' is not defined` | Cells were run out of order. Use **Kernel → Restart Kernel and Run All Cells** |
| `FileNotFoundError: 'data/...'` | The notebook is in `notebooks/`, so paths need `../` in front, e.g. `../data/...` and `../figures/...` |
| `'jupyter' is not recognized` | Start it with `py -m jupyterlab` instead |

### Optional: run the scripts without Jupyter
From the main project folder, run:
```
py src/eda_plot.py
py src/regression_model.py
```
The first saves the charts to `figures/`. The second runs the OLS regressions of each indicator on wealth quintile rank and saves the full output to `report/abuja_regression_summary.txt`.

To stop Jupyter, save your work, then press **Ctrl + C** twice in the Command Prompt window.

## Limitations

- The NDHS does not report results by area council. All statements about the satellite councils are inferences.
- FCT samples are small (437 married women; 158 women with a recent birth in 2023-24), so estimates are imprecise and differences between the FCT and Nigeria were not formally tested.
- The wealth regressions use only five national quintile averages. They have very little statistical power and cannot support conclusions about individual women (ecological fallacy).
- Population figures are projections from the 2006 census, applying the same growth rate to all six councils.
- The core-satellite split is not perfect: poorer peri-urban areas such as Mpape and Nyanya are part of AMAC.
- FHIS enrolment and cost figures are rough estimates, because detailed FCT data are not published.

## Main data sources

- Federal Ministry of Health and Social Welfare, NPC & ICF. (2024). *Nigeria Demographic and Health Survey 2023-24: Key indicators report.* https://dhsprogram.com/pubs/pdf/PR157/PR157.pdf
- National Population Commission & ICF. (2019). *2018 Nigeria DHS key findings.* https://dhsprogram.com/pubs/pdf/SR264/SR264.pdf
- City Population. (2022). *Federal Capital Territory (Nigeria): Administrative division.* https://citypopulation.de/en/nigeria/admin/NGA015__federal_capital_territory

The full reference list is in the policy paper in `report/`.

## Citation

Okoro, E. C. (2026). *Addressing maternal health and fertility disparities between Abuja's municipal core and satellite area councils* [Policy paper and Python analysis]. HSE University.

## LLM Use

I used Claude by Anthropic, which is an AI assistant to help write and debug the python code, data processing in the analysis. I went ahead to review the code and ran it and help explain the python code to me step by step.

AI assistant was not used in writing the article, the interpretation of the results or its reference as it is an original policy paper written by me.
