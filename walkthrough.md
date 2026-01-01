# Nigeria Inflation Analysis Walkthrough

This document provides a deep dive into the historical inflation trends of Nigeria from 1960 to 2019, based on the analysis of `Inflation Rate in Nigeria.xlsx`.

---

## 🖼️ Executive Summary Presentation

These summary images capture all key details from the analysis in the new **Dark Forest** theme.

:::carousel
![Executive Summary 1 - Highlights](visualizations/executive_summary_1.png)

<!-- slide -->

![Executive Summary 2 - Stats & Volatility](visualizations/executive_summary_2.png)

<!-- slide -->

![Dashboard View](visualizations/dashboard_metrics.png)
:::

---

## 📊 High-Level Summary

| Metric                | Value | Year        |
| :-------------------- | :---- | :---------- |
| **Average Inflation** | 15.8% | 1960 - 2019 |
| **Historical Peak**   | 72.8% | 1995        |
| **Historical Low**    | -3.7% | 1967        |
| **Recent Rate**       | 11.4% | 2019        |

---

## 📈 Visual Insights

### Historical Trend (1960 - 2019)

The long-term trend reveals a period of relative stability in the early decades, followed by extreme volatility and hyperinflation in the late 80s and 90s.

![Historical Inflation Trend](visualizations/historical_trend.png)

### Decade-over-Decade Performance

When grouped by decade, we see the 1990s as the most unstable period, while the 1960s were the most stable.

![Decade Performance](visualizations/decade_performance.png)

### Recent Volatility (Last 20 Years)

Looking at the most recent 20 years, inflation has stabilized compared to the 90s but remains elevated, with frequent year-over-year fluctuations.

![Year-over-Year Change](visualizations/yoy_volatility.png)

---

## 💡 Key Learnings

1.  **The 1995 Hyperinflation:** The unprecedented peak of **72.8%** in 1995 marks the most severe economic challenge in the dataset, driven by various macroeconomic factors of that era.
2.  **The Deflationary 1967:** A rare deflationary event (**-3.7%**) occurred in 1967, likely linked to the onset of the Nigerian Civil War.
3.  **Core Volatility:** Nigeria’s economy historically demonstrates high sensitivity to external and internal shocks, with a standard deviation of **15.4%** in inflation rates.

---

## 🖥️ Interactive Dashboard

I have built a premium, dark-themed interactive dashboard featuring:

- **Integrated Header Filters:** Compact Decade and Year controls located directly in the header for easy access.
- Real-time tooltips for exact values.
- Interactive Legend and hover effects.
- Modern Glassmorphism UI.

**Files Created:**

- [index.html](index.html) - Main Dashboard
- [style.css](style.css) - Design System
- [script.js](script.js) - Visualization Logic
- [inflation_analysis.json](inflation_analysis.json) - Processed Data
