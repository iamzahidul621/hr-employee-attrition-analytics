
# HR Employee Attrition & Workforce Analytics

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![Data Analytics](https://img.shields.io/badge/Data-Analytics-168B8B?style=flat-square)
![Data Validation](https://img.shields.io/badge/Data-Validation-2E8B57?style=flat-square)

## Project Overview

An HR workforce analytics project exploring employee attrition,
retention patterns, departmental performance, and the relationship
between overtime and employee turnover using synthetic data.

The project implements a structured Python-based data analytics
workflow, including data inspection, preprocessing, validation,
feature engineering, exploratory data analysis, business KPI
calculation, and automated report generation.

## HR Analytics Dashboard

![HR Workforce Analytics](images/hr_attrition_dashboard.png)

The static dashboard summarizes key workforce metrics and
attrition patterns across departments, age groups, and overtime status.

## Business Objectives

- Calculate employee attrition and retention rates.
- Assess and validate workforce data quality.
- Identify departments with higher employee turnover.
- Analyze attrition patterns across age groups.
- Evaluate the relationship between overtime and attrition.
- Generate structured analytical reports.
- Support workforce planning and retention strategies.

## Dataset Overview

The project uses a synthetic HR dataset containing 1,500
employee records.

| Attribute | Description |
|---|---|
| Total Records | 1,500 |
| Original Features | 5 |
| Processed Features | 7 |
| Departments | 5 |
| Age Groups | 5 |
| Missing Values | 0 |
| Duplicate Records | 0 |

### Dataset Attributes

| Column | Description |
|---|---|
| employee_id | Unique employee identifier |
| department | Employee department |
| age_group | Employee age range |
| overtime | Employee overtime status |
| attrition | Whether the employee left |
| attrition_flag | Binary attrition indicator |
| overtime_flag | Binary overtime indicator |

The final two attributes are generated during feature engineering.

## Project Architecture

```mermaid
flowchart TD
    A[Raw HR Dataset] --> B[Data Inspection]
    B --> C[Data Preprocessing]
    C --> D[Data Validation]
    D --> E[Feature Engineering]
    E --> F[Processed Dataset]
    F --> G[Exploratory Data Analysis]
    G --> H[Business KPI Calculation]
    G --> I[Department and Age Analysis]
    G --> J[Overtime Analysis]
    H --> K[CSV Reports]
    I --> K
    J --> K
    K --> L[Static Dashboard Summary]
```

The dashboard is supplied as a static visualization of the
same analytical results.

## Implementation Methodology

### 1. Data Inspection and Preprocessing

Implemented in `scripts/preprocess_data.py`.

- Dataset loading and structural inspection.
- Column name and categorical data standardization.
- Missing value detection.
- Duplicate record detection and removal where applicable.
- Employee identifier uniqueness validation.
- Categorical business rule validation.
- Export of the validated dataset.

The original synthetic dataset contained no missing values
or duplicate records. All 1,500 employee records were retained.

### 2. Feature Engineering

Generated additional numerical attributes to support
efficient aggregation and analysis.

| Feature | Transformation |
|---|---|
| attrition_flag | Yes = 1, No = 0 |
| overtime_flag | Yes = 1, No = 0 |

### 3. Exploratory Data Analysis

Implemented in `scripts/hr_analysis.py`.

- Workforce KPI calculation.
- Departmental performance analysis.
- Age-group attrition analysis.
- Employee overtime analysis.
- Attrition rate comparisons.
- Group-based data aggregation and sorting.
- Automated CSV report generation.

### 4. Business Intelligence Visualization

The static dashboard presents:

- Total employee count.
- Employee attrition and retention rates.
- Departmental attrition comparison.
- Employee retention distribution.
- Age-group attrition analysis.
- Overtime and attrition comparison.

## Key Performance Indicators

| Metric | Result |
|---|---:|
| Total Employees | 1,500 |
| Employees Who Left | 240 |
| Retained Employees | 1,260 |
| Attrition Rate | 16.0% |
| Retention Rate | 84.0% |

### KPI Formulas

- Attrition Rate = Employees Who Left / Total Employees × 100
- Retention Rate = Retained Employees / Total Employees × 100

## Business Analysis Results

### Departmental Attrition

| Department | Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| Sales | 420 | 92 | 21.90% |
| Operations | 400 | 60 | 15.00% |
| IT | 300 | 42 | 14.00% |
| HR | 160 | 20 | 12.50% |
| Finance | 220 | 26 | 11.82% |

### Attrition by Age Group

| Age Group | Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| 18–25 | 220 | 56 | 25.45% |
| 26–35 | 520 | 95 | 18.27% |
| 36–45 | 400 | 49 | 12.25% |
| 46–55 | 260 | 30 | 11.54% |
| 56+ | 100 | 10 | 10.00% |

### Overtime and Attrition

| Overtime Status | Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| Yes | 420 | 112 | 26.67% |
| No | 1,080 | 128 | 11.85% |

## Key Findings

- Sales recorded the highest departmental attrition rate at 21.90%.
- Employees aged 18–25 recorded the highest age-group attrition
  rate at 25.45%.
- Employees working overtime recorded an attrition rate of 26.67%,
  compared to 11.85% among employees not working overtime.
- The observed attrition rate was approximately 2.25 times higher
  among employees working overtime.
- The overall workforce retention rate was 84%.

## Business Recommendations

Within the simulated business scenario:

- Investigate potential causes of employee turnover in Sales.
- Strengthen onboarding and employee engagement initiatives.
- Review workload distribution and overtime policies.
- Evaluate employee development and retention programs.
- Implement regular workforce performance reporting.

## Automated Reports

The Python analysis script generates the following reports:

| Report | Purpose |
|---|---|
| kpi_summary.csv | Overall workforce KPIs |
| attrition_by_department.csv | Departmental attrition analysis |
| attrition_by_age_group.csv | Age-based attrition analysis |
| attrition_by_overtime.csv | Overtime-related attrition analysis |

These reports can also be imported into Excel or business
intelligence tools for further analysis.

## Technologies Used

| Area | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas |
| Data Validation | Python, Pandas |
| Data Visualization | Matplotlib-based static dashboard |
| Data Storage | CSV |
| Reporting | Automated CSV reports |
| Development | Visual Studio Code |
| Version Control | Git, GitHub |

## Repository Structure

```text
hr-employee-attrition-analytics/
├── data/
│   ├── hr_employee_data.csv
│   └── hr_employee_cleaned.csv
├── images/
│   └── hr_attrition_dashboard.png
├── reports/
│   ├── kpi_summary.csv
│   ├── attrition_by_department.csv
│   ├── attrition_by_age_group.csv
│   └── attrition_by_overtime.csv
├── scripts/
│   ├── preprocess_data.py
│   └── hr_analysis.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/iamzahidul621/hr-employee-attrition-analytics.git
cd hr-employee-attrition-analytics
```

### 2. Create a Python virtual environment

```powershell
python -m venv .venv
```

### 3. Install dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Run data preprocessing

```powershell
.\.venv\Scripts\python.exe scripts/preprocess_data.py
```

This generates the validated and transformed HR dataset.

### 5. Run business analysis

```powershell
.\.venv\Scripts\python.exe scripts/hr_analysis.py
```

This calculates business KPIs and generates the analytical
reports inside the `reports` directory.

## Limitations

- The dataset is synthetic and constructed for educational
  and portfolio demonstration purposes.
- The results do not represent an actual organization's workforce.
- The dashboard is a static visualization supplied separately.
- The Python scripts reproduce the underlying statistics and
  reports but do not render the dashboard image.
- Observed associations do not establish causation.

## Professional Portfolio

**MD Zahidul Islam**

Data Analytics | Business Intelligence | Quality Assurance

- [Professional Portfolio](https://iamzahidul621.github.io/)
- [GitHub](https://github.com/iamzahidul621)
- [LinkedIn](https://www.linkedin.com/in/md-zahidul-islam~/)
- [Email](mailto:iamzahidul621@gmail.com)
