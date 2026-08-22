Customer Energy Consumption Segmentation Analysis

## Project Description

### Title
**Customer Segmentation & Behavioral Profiling for Energy Consumption Analysis**

---

### Project Overview
This project analyzed household energy usage patterns across different demographics in Nairobi to segment utility customers using K-Means Clustering. The project identified 3 distinct operational profiles based on household consumption, income levels, and household size. 

---

### Dataset Used
* **Dataset Name:** `energy_consumption_data.csv`
* **Dataset Size:** 1,000 household records
* **Key Attributes:**
  * `customer_id`: Unique identifier for each household.
  * `energy_consumption`: Monthly energy usage measured in kilowatt-hours (kWh).
  * `location`: Regional categorization (`Nairobi`).
  * `household_size`: Total number of residents living in the household (ranging from 1 to 10).
  * `monthly_income`: Total monthly household income.

---

### Tools Used
* **Programming Language:** Python 3
* **Development Environment:** Visual Studio Code (VS Code) & Git Bash Terminal
* **Data Processing & Manipulation:** `pandas`, `numpy`
* **Machine Learning & Preprocessing:** `scikit-learn` (`StandardScaler`, `KMeans`, `silhouette_score`)
* **Data Visualization:** `matplotlib`, `seaborn`
* **Version Control & Management:** Git & GitHub

---

### Analysis Performed
1. **Exploratory Data Analysis (EDA):**
   * Generated summary statistics (mean, median, standard deviation, quartiles) across all numerical attributes.
   * Visualized consumption distributions and regional variance using histograms and boxplots.
   * Evaluated correlation matrices to assess linear relationships between income, household size, and kWh usage.
2. **Feature Preprocessing & Scaling:**
   * Handled feature scaling using `StandardScaler` to transform `energy_consumption`, `monthly_income`, and `household_size` into normalized $z$-scores ($\mu=0, \sigma=1$), ensuring uniform metric distance calculation in K-Means.
3. **Unsupervised Customer Clustering:**
   * Applied the **K-Means Clustering** algorithm to segment households.
   * Evaluated cluster compactness and separator quality across $k \in [2, 6]$ using **Inertia (Sum of Squared Errors)** and **Silhouette Scores**.
   * Selected $k = 3$ optimal customer archetypes.
4. **Cluster Profiling & Behavioral Analysis:**
   * Aggregated feature means across cluster labels to build detailed demographic and behavioral personas.
   * Plotted multi-attribute scatter plots and bar charts to communicate segment differences visually.

---

### Insights Gleaned
* **Segment 1: Large Family / High Demand (38.0% of households)**
  * *Profile:* Large households averaging 8.4 occupants with moderate-to-high income (~$5,780.32).
  * *Behavior:* Highest overall average energy consumption (532.90 kWh/month). Usage in this segment is primarily driven by occupancy scale rather than income.
* **Segment 2: Budget-Conscious Homes (31.6% of households)**
  * *Profile:* Lower-income tier averaging ~$2,013.61 in monthly income with mid-sized families (4.2 members).
  * *Behavior:* Moderate energy usage (504.09 kWh/month). This group exhibits the highest energy expenditure relative to household income, making them sensitive to utility tariff changes.
* **Segment 3: High-Income Compact Homes (30.4% of households)**
  * *Profile:* Affluent households averaging ~$7,406.25 monthly income living in smaller residences (3.1 members).
  * *Behavior:* Lowest overall energy consumption (464.11 kWh/month), reflecting low baseline usage despite high discretionary purchasing power.
* **Non-Linear Dynamics:** Linear correlation analysis showed virtually zero direct correlation between single features ($r \approx 0.028$ for household size, $r \approx -0.006$ for income), demonstrating why multi-feature clustering was required to reveal meaningful segments.

---

### Challenges Faced
1. **Feature Scale Disparity:**
   * *Challenge:* `monthly_income` values were significantly larger in scale (up to 10,000) compared to `household_size` (1 to 10), which initially caused unscaled distance calculations to be dominated by income.
   * *Resolution:* Implemented $z$-score standardization via `StandardScaler()` prior to running K-Means.
2. **Environment & Dependency Configuration:**
   * *Challenge:* Encountered environment setup issues, including terminal package download freezes and `ModuleNotFoundError` / `FileNotFoundError` when executing scripts in VS Code across different Python interpreters.
   * *Resolution:* Standardized execution using relative directory pathing (`os.path`) and aligned the VS Code interpreter with the local Python environment using `Python: Select Interpreter`.
3. **Evaluating Synthetic Uniform Distributions:**
   * *Challenge:* The dataset displayed uniform feature distributions, requiring robust evaluation metrics (Inertia & Silhouette Analysis) to validate cluster quality rather than relying on intuitive visual grouping alone.
