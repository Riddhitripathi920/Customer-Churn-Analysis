# Customer Churn Analysis

## Project Overview
This project analyzes customer churn patterns using the Telco Customer Churn dataset. The objective is to identify customer characteristics and service-related factors associated with customer churn and provide data-driven business recommendations.

## Objectives
- Explore and understand customer data.
- Clean and preprocess the dataset.
- Calculate customer churn and retention rates.
- Analyze churn across different customer segments.
- Create visualizations to communicate findings.
- Provide actionable business recommendations.

## Tools and Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Dataset
The project uses the Telco Customer Churn dataset containing 7,043 customer records and 21 columns.

The dataset includes customer demographics, account information, subscribed services, monthly charges, total charges, and churn status.

## Project Structure
```text
Customer-Churn-Analysis/
│
├── graphs/
│   ├── customer_churn_count.png
│   ├── churn_by_contract.png
│   ├── churn_by_tenure.png
│   └── ... other visualizations
│
├── customer_churn.csv
├── cleaned_churn.csv
├── churn_analysis.py
├── business_insights.txt
└── README.md
```
## Visualizations

### 1. Overall Customer Churn
![Customer Churn Count](graphs/customer_churn_count.png)

### 2. Churn by Contract Type
![Churn by Contract](graphs/churn_by_contract.png)

### 3. Churn by Customer Tenure
![Churn by Tenure](graphs/churn_by_tenure.png)

### 4. Churn by Payment Method
![Churn by Payment Method](graphs/churn_by_payment_method.png)

### 5. Churn by Internet Service
![Churn by Internet Service](graphs/churn_by_internet_service.png)

### 6. Churn by Technical Support
![Churn by Technical Support](graphs/churn_by_technical_support.png)

### 7. Average Monthly Charges by Churn
![Monthly Charges by Churn](graphs/monthly_charges_by_churn.png)

### 8. Churn by Online Security
![Churn by Online Security](graphs/churn_by_online_security.png)

## Analysis Performed
1. Data loading and exploration
2. Data cleaning and preprocessing
3. Overall customer churn and retention analysis
4. Churn by contract type
5. Churn by customer tenure
6. Churn by payment method
7. Churn by internet service
8. Churn by technical support
9. Churn by monthly charges
10. Churn by customer demographics and subscribed services

## Key Findings

- Overall customer churn rate: **26.54%**
- Month-to-month contract churn: **42.71%**
- Two-year contract churn: **2.83%**
- Customers with 0–12 months of tenure have a churn rate of **47.44%**.
- Electronic check users have the highest churn rate at **45.29%**.
- Fiber optic customers have a churn rate of **41.89%**.
- Customers without technical support have a churn rate of **41.64%**.

## Business Recommendations
- Improve onboarding and engagement for new customers.
- Encourage longer-term contracts through suitable incentives.
- Investigate payment-related issues among electronic check users.
- Review fiber optic service quality and customer expectations.
- Improve access to technical support.
- Evaluate pricing and customer satisfaction.

## How to Run the Project

1. Clone or download this repository.
2. Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

3. Open the project folder in VS Code.
4. Run the Python script:

```bash
python churn_analysis.py
```

## Conclusion
This project demonstrates the use of Python for data cleaning, exploratory data analysis, visualization, and business insight generation.

The findings highlight several customer segments that may benefit from targeted retention strategies.

---

**Project Category:** Data Analytics  
**Language:** Python