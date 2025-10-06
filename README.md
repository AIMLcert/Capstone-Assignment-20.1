### Project Title
**Buy vs. Rent in 2025–2026: A State-Level Cash-Flow Comparison**

**Author:** Siddarth R Mannem

---

#### Executive summary
This project analyzes whether it is financially better to **buy or rent a home in the U.S. during 2025–2026**, based on 5-year projected cash-flow comparisons across states. Using data from Zillow, FRED, and government sources, we model total housing costs for both scenarios—including mortgage payments, rent, taxes, insurance, and maintenance—to produce clear, data-driven insights.  

The Exploratory Data Analysis (EDA) in this phase reveals key patterns linking **price-to-rent ratios**, **mortgage rates**, and **state tax policies** to overall cost efficiency. A baseline **Linear Regression model** provides an interpretable starting point for predictive analysis, setting the stage for advanced modeling and sensitivity analysis in later modules.

---

#### Rationale
Why should anyone care about this question?

A: Housing affordability and ownership decisions are among the most consequential financial choices individuals make. Rising mortgage rates and uneven rent growth across states have made the **buy vs. rent question** increasingly complex.  
Understanding how macroeconomic trends and state-level variables influence these costs allows potential homeowners and policymakers to make more informed decisions. This analysis provides an objective, data-driven framework to compare housing options under realistic financial conditions.

---

#### Research Question
What are you trying to answer?

A: **“Can we help people decide whether to buy or rent a home in 2025–2026 by comparing projected total costs, using housing prices, rent, and interest rate data across U.S. states?”**

The study aims to estimate **5-year total cash outflows** for both buying and renting, highlight state-level disparities, and identify the major financial drivers of the decision.

---

#### Data Sources
What data will you use to answer you question?

| Source | Data Collected | Frequency / Level |
|--------|----------------|------------------|
| **Zillow Research** | Median home prices, median rents | Monthly, by state |
| **FRED (Federal Reserve)** | 30-year fixed mortgage interest rates | Monthly, national |
| **U.S. Census & State Tax Boards** | Property tax rates | Annual, by state |
| **NAHB / Insurance Institute** | Annual maintenance and insurance cost percentages | Annual, by state |
| **Zillow / Redfin** | Historical appreciation and rent growth trends | Monthly, by state |

All datasets were merged at the **State–Month** grain for consistency, with standardized date formats and state codes.

- Base Data Sources are: 
    - zillow_state_prices.csv
    - zillow_state_rents.csv
    - fred_mortgage_rate.csv
    - state_property_tax_rates_3yr_avg.csv
    - state_cost_params.csv
    - state_tax_share_3yr_avg.csv
    - growth_history.csv
    - model_training_frame.csv 
      - Info: This is the Master dataset that merges all the data sources I’ve collected. 
---

#### Methodology
What methods are you using to answer the question?
1. **Data Cleaning & Integration**
   - Standardized all datasets to `state` and `date (month)` format.  
   - Addressed missingness and aligned date ranges (2018–2026).  
   - Winsorized extreme price and rent values (1st–99th percentiles).  

2. **Feature Engineering**
   - Derived key metrics:  
     - `price_to_rent = median_price / (12 * median_rent)`  
     - `pmt_pi`: monthly principal + interest based on mortgage rate  
     - Monthly costs for property tax, insurance, and maintenance  
   - Computed **5-year total costs**:  
     - `buy_5yr_cash` vs `rent_5yr_cash`  
     - Target variable: `delta_5yr_cash = buy_5yr_cash − rent_5yr_cash`

3. **Exploratory Data Analysis (EDA)**
   - Correlation matrix across price, rent, mortgage rate, and costs  
   - Scatter plots (price-to-rent vs. ΔCost_5yr)  
   - State-level and temporal trend visualization (e.g., California focus)  
   - Outlier analysis for unusually high or low ΔCost_5yr states

4. **Baseline Model (Module ≤ 10)**
   - **Model:** Linear Regression predicting `delta_5yr_cash`  
   - **Features:** `price_to_rent`, `mortgage_rate`, `tax_rate`, `ins_pct`, `maint_pct`  
   - **Evaluation:** 5-fold TimeSeriesSplit to prevent leakage  
   - **Metrics:** Mean Absolute Error (MAE), R²  

5. **Visualization**
   - Heatmap of correlations  
   - Trend lines for key states (e.g., California)  
   - Scatter plots to show mortgage rate sensitivity  
   - Choropleth (optional) showing buy-vs-rent preference by state

---

#### Results
What did your research find?
#### Key Insights
1. **Mortgage rates** are the strongest driver of buy-vs-rent outcomes — a 25% increase can flip affordability in 1 out of 4 states.
2. **Low-tax states** (CA, HI, NV) remain more favorable for ownership even under moderate rate increases.
3. **High-tax states** (NJ, IL, TX) face steep ownership costs; renting remains optimal beyond 6% mortgage rates.
4. Rent-to-price ratios cluster between **4–6%**, with outlier states (MS, WV, OK) exceeding 8%, implying stronger rental yields.
5. Insurance and maintenance inflation (e.g., in southern states) further erode buy attractiveness.

#### Visual Highlights
- Correlation Heatmap — housing, tax, and rate relationships.
- Rent-to-Price vs Mortgage Rate scatter.
- State-wise “Buy Favorability” heatmap under HighRates scenario.
- Logistic regression feature importances for buy prediction.

---

#### Next steps
What suggestions do you have for next steps?
1. **Enhance Model Scope (Module 24)**  
   - Add appreciation and rent growth to model future equity and inflation effects.  
   - Include tax deductions and sale transaction costs in NPV analysis.

2. **Scenario Analysis**  
   - Simulate changes in mortgage rates (±1%), appreciation rates, and rent growth.  
   - Quantify break-even points where buying becomes cheaper.

3. **Visualization Improvements**  
   - Develop interactive dashboards showing buy-vs-rent recommendation maps per state.

4. **Policy & Consumer Insights**  
   - Provide state-level insights to policymakers and buyers for affordability guidance.

---

#### Outline of project

- [Notebook 0: Data Ingestion & Preparation](notebooks/00_data_ingestion.ipynb)  
  *Collects and cleans raw data from Zillow (prices, rents), FRED (mortgage rates), and tax/insurance sources.  
  Standardizes states/dates and merges all sources into `master_housing_dataset.csv`.*

- [Notebook 1: Initial Report & EDA](notebooks/01_initial_report_eda.ipynb)  
  *Performs exploratory data analysis (EDA), variable correlation checks, and visual insights to identify key drivers in buy-vs-rent dynamics.*

- [Notebook 2: Cost Projection Model](notebooks/02_cost_projection_model.ipynb)  
  *Implements feature engineering (mortgage cost, taxes, insurance, maintenance) and baseline ML models (Logistic & Linear Regression) for buy-vs-rent prediction.*

- [Notebook 3: Scenario & Sensitivity Analysis (Module 24)](notebooks/03_scenario_analysis.ipynb)  
  *Simulates interest rate, tax, and cost variations across states to visualize buy-favorability shifts and policy sensitivity.*

---

##### Contact and Further Information
**Author:** Siddarth R Mannem
**Email:** [siddharth451m@gmail.com]  
**Program:** Berkeley AI/ML Professional Certificate  
**GitHub Repository:** [Capstone Assignment 20.1 EDA](https://github.com/AIMLcert/Capstone-Assignment-20.1)  
**Location:** California, USA