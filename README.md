
# HR Employee Attrition & Workforce Analytics

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Data Analytics](https://img.shields.io/badge/Data-Analytics-168B8B?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

## Project Overview

An HR workforce analytics project exploring employee attrition,
retention patterns, departmental performance, and the relationship
between overtime and employee turnover using synthetic data.

## HR Analytics Dashboard

![HR Workforce Analytics](images/hr_attrition_dashboard.png)

## Business Objectives

- Calculate employee attrition and retention rates.
- Identify departments with higher employee turnover.
- Analyze attrition patterns across age groups.
- Evaluate the relationship between overtime and attrition.
- Support workforce planning and retention strategies.

## Key Performance Indicators

| Metric | Result |
|---|---:|
| Total Employees | 1,500 |
| Employees Who Left | 240 |
| Retained Employees | 1,260 |
| Attrition Rate | 16.0% |
| Retention Rate | 84.0% |

## Key Findings

- Sales recorded the highest departmental attrition rate at 21.9%.
- Employees aged 18–25 recorded an attrition rate of 25.5%.
- Employees working overtime recorded an attrition rate of 26.7%, compared to 11.9% among those not working overtime.

## Business Recommendations

- Investigate potential causes of employee turnover in Sales.
- Strengthen onboarding and employee engagement initiatives.
- Review workload distribution and overtime policies.

## Technologies

- Python
- Pandas
- CSV
- Matplotlib-based static visualization
- VS Code
- Git and GitHub

## Repository Structure

```text
hr-employee-attrition-analytics/
├── data/
│   └── hr_employee_data.csv
├── images/
│   └── hr_attrition_dashboard.png
├── scripts/
│   └── hr_analysis.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Getting Started

Clone the repository:

```bash
git clone https://github.com/iamzahidul621/hr-employee-attrition-analytics.git
cd hr-employee-attrition-analytics
```

Install dependencies and run the analysis:

```bash
python -m pip install -r requirements.txt
python scripts/hr_analysis.py
```

## Limitations

The dataset is synthetic and constructed for educational
and portfolio demonstration purposes.

The dashboard is a static visualization. The Python analysis
script reproduces its summary statistics but does not render
the dashboard image.

Observed associations do not establish causation.

## Portfolio

**MD Zahidul Islam**

Data Analytics | Business Intelligence | Quality Assurance

- [Portfolio](https://iamzahidul621.github.io/)
- [GitHub](https://github.com/iamzahidul621)
- [LinkedIn](https://www.linkedin.com/in/md-zahidul-islam~/)

## License

MIT License.
