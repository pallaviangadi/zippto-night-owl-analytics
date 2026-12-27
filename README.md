# zippto-night-owl-analytics
Data analytics project evaluating late-night order profitability and free-delivery experiments.
# 🌙 Zippto Night Owl Analytics

### Are Late-Night Orders Making or Losing Money?

## 1. Project Overview

Zippto is a 10-minute grocery delivery platform that introduced late-night delivery between 12:00 AM and 4:00 AM across four Indian cities.

This project analyzes whether late-night orders are financially sustainable and evaluates the impact of a free-delivery experiment on customer ordering behavior.

## 2. Business Objectives

- Measure late-night order demand.
- Compare daytime and nighttime performance.
- Evaluate contribution margin and profitability.
- Identify city-wise profitability differences.
- Analyze customer repeat behavior.
- Measure the impact of free delivery using an experiment.

## 3. Tools and Technologies

- Python
- Pandas
- NumPy
- Plotly
- Streamlit
- Google Colab
- GitHub

## 4. Dataset

The analysis uses order, customer, store, rider, refund, cost, and experiment-assignment data.

The dataset covers 16 weeks of order activity.

Analysis period for the night-service launch: 28 September 2026 – 22 November 2026.

## 5. Data Cleaning

The project includes:

- Removal of 1,133 exact duplicate rows.
- Removal of 2,569 additional duplicate order records.
- Standardization of city names.
- Conversion of UTC timestamps into Indian Standard Time.
- Exclusion of test orders.
- Separation of refund records from delivered orders.

Final cleaned delivered orders: **316,981**.

## 6. Key Findings

| Metric | Result |
|---|---:|
| Launch-period orders | 173,726 |
| Night orders | 29,343 |
| Night order share | 16.89% |
| Day AOV | ₹575.30 |
| Night AOV | ₹475.08 |
| Day on-time delivery | 66.58% |
| Night on-time delivery | 80.31% |
| Night repeat rate | 85.72% |
| Day refund rate | 1.81% |
| Night refund rate | 2.72% |
| Night contribution per order | -₹21.52 |

## 7. Free Delivery Experiment

The experiment compared customers assigned to free delivery with a control group.

- Control customers: 20,902
- Free-delivery customers: 21,098
- Night orders per control user: 0.6501
- Night orders per free-delivery user: 0.7467
- Increase in night orders per assigned user: 14.85%

The experiment showed increased ordering activity, but variable contribution per order declined.

## 8. Business Recommendation

Avoid a full-scale free-delivery rollout without further testing.

Night delivery has strong repeat usage and better on-time performance, but the current economics show a negative contribution margin after allocating night-store costs.

Prioritize city-level optimization, targeted promotions, and improvements in late-night operating costs.

## 9. Dashboard

The interactive dashboard is built using Streamlit and Plotly.

**Live Dashboard:** [Add your deployed dashboard URL here]

## 10. Project Structure

```text
zippto-night-owl-analytics/
│
├── app.py
├── orders.csv
├── experiment.csv
├── requirements.txt
└── README.md
```

## 11. Conclusion

This project demonstrates how data analytics and experimentation can support business decisions by connecting customer demand with operational performance and unit economics.

The key lesson is that higher order volume does not automatically mean higher profitability.

---

**Project:** Zippto Night Owl Analytics  
**Track:** Data Analyst (Gen AI)  
**Tools:** Python, Pandas, Plotly, Streamlit
