# Inflation vs Real Interest Rate Analysis Dashboard

## Overview

The Inflation vs Real Interest Rate Analysis Dashboard is an interactive economic analytics project developed using **Python**, **Streamlit**, and **Machine Learning** techniques.

The project explores the relationship between **Inflation** and **Real Interest Rates** in India from **2013–2022** using:

* Correlation Analysis
* Trend Analysis
* Linear Regression
* Predictive Analytics

The dashboard provides interactive visualizations and predictive tools to understand how monetary policy impacts inflation trends. 

---

## Project Files

### `app(1).py`

Main Streamlit application containing:

* Interactive dashboard
* Trend analysis visualizations
* Correlation heatmaps
* Linear regression analysis
* Inflation prediction tool

### `Book1.xlsx`

Dataset containing:

* Year-wise inflation data
* Real interest rates
* Economic indicators for India (2013–2022)

### `python presentation.pdf`

Project presentation explaining:

* Project objective
* Data overview
* Correlation analysis
* Regression analysis
* Predictive analysis
* Key findings and insights 

---

## Objective

The primary objective of this project is to:

* Analyze the relationship between inflation and real interest rates
* Understand economic trends over time
* Apply statistical and regression analysis
* Build predictive models for inflation estimation
* Visualize economic data interactively

According to the project presentation, the study focuses on assessing the effectiveness of monetary policy using inflation and interest rate trends. 

---

## Technologies Used

### Programming & Data Analysis

* Python
* Pandas
* NumPy

### Visualization

* Plotly
* Streamlit

### Machine Learning

* Scikit-learn
* Linear Regression

---

## Dataset Information

| Attribute              | Description                 |
| ---------------------- | --------------------------- |
| Year                   | Time period (2013–2022)     |
| Real Interest Rate (%) | Real lending interest rates |
| Inflation              | Annual inflation percentage |

### Data Source

* World Bank – World Development Indicators 

### Country

* India

---

## Key Features of the Dashboard

### 1. Dataset Preview

Displays the raw dataset interactively within the dashboard.

### 2. Trend Analysis

Visualizes:

* Inflation trends over time
* Real interest rate trends
* Economic movement patterns

The line chart highlights how lower interest rates often coincide with higher inflation periods. 

### 3. Correlation Analysis

A correlation heatmap is generated to measure relationships between variables.

Key findings:

* Strong negative correlation between inflation and real interest rate
* Moderate decline in real interest rates over time
* Slight increase in inflation over years 

### 4. Regression Analysis

Applies **Linear Regression** where:

* Dependent Variable (Y): Inflation
* Independent Variable (X): Real Interest Rate (%) 

The regression model calculates:

* Intercept
* Coefficient
* R-squared value

### 5. Interactive Inflation Prediction Tool

Users can:

* Select interest rates using a slider
* Predict future inflation values dynamically

The Streamlit slider enables interactive economic scenario analysis. 

---

## Statistical & Analytical Methods Used

### Descriptive Analysis

* Summary statistics
* Mean
* Trend interpretation

### Correlation Analysis

Used to determine:

* Direction of relationship
* Strength of relationship

### Linear Regression

Used for:

* Modeling inflation behavior
* Predicting inflation trends
* Understanding policy impacts

---

## Key Insights

Some major insights derived from the project include:

* Inflation and real interest rates show a strong inverse relationship.
* Inflation tends to rise when real interest rates fall.
* Real interest rates showed a declining trend after 2017.
* The regression model demonstrates a strong negative relationship between variables.
* Interest rate adjustments significantly influence inflation behavior. 

---

## How to Run the Project

### Install Required Libraries

```bash
pip install pandas plotly streamlit scikit-learn openpyxl
```

### Run the Streamlit Dashboard

```bash
streamlit run app(1).py
```

---

## Dashboard Visualizations

The dashboard includes:

* Line Charts
* Correlation Heatmaps
* Scatter Plots
* Regression Lines
* Interactive Sliders
* Predicted Inflation Outputs

---

## Learning Outcomes

This project helped strengthen skills in:

* Economic Data Analysis
* Regression Modeling
* Correlation Analysis
* Predictive Analytics
* Streamlit Dashboard Development
* Data Visualization
* Statistical Interpretation

---

## Future Improvements

Potential future enhancements:

* Add multi-country comparison
* Integrate real-time economic APIs
* Use advanced forecasting models
* Include unemployment and GDP indicators
* Deploy dashboard on cloud platforms

---

## Conclusion

This project demonstrates how statistical analysis and machine learning can be used to study macroeconomic indicators and predict inflation trends. By combining economic theory with interactive visualization tools, the dashboard provides meaningful insights into the relationship between inflation and real interest rates.

