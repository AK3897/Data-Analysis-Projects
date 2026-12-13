# Customer Churn Analysis and Retention Strategy

**Project type:** GCI World final assignment, November 2026  
**Tools:** Python, pandas, NumPy, scikit-learn

## Overview

For my final assignment, I explored how a telecommunications company could identify customers at risk of leaving and use that information to plan a more focused retention program. I combined exploratory data analysis, predictive modelling and business analysis to develop a proposal for a controlled retention pilot.

## Business question

With limited customer service capacity, which accounts should the company prioritize for retention outreach?

I focused on predicting churn within 31 to 60 days of the observation date. My goal was to rank customers by risk, rather than assume that a prediction alone would prevent churn.

## Dataset

I worked with a course-provided customer dataset containing 100,000 unique customers. It included information on usage, billing, tenure, devices and service history. The observed churn rate in the sample was 49.6%.

For the business proposal, I considered Saudi Arabia as a hypothetical operating market and compared local telecommunications context with global trends. The supplied data did not contain geographic information, so I do not interpret the model results as specific to Saudi Arabia.

## Approach

1. I merged the customer and account records and checked for duplicate customer IDs.
2. I explored customer characteristics and their relationship with churn.
3. I compared a logistic regression baseline with a histogram-based gradient boosting classifier.
4. I evaluated ranking performance using ROC-AUC and measured how many churners could be identified within the highest-risk 20% of accounts.
5. I developed a retention pilot and an illustrative business value calculation.

## Model evaluation

![Customer churn ranking results](results.svg)

| Metric | Logistic regression | Gradient boosting |
| :--- | ---: | ---: |
| ROC-AUC | 0.625 | 0.685 |
| Churn rate among highest-risk 20% | 64.4% | 72.5% |
| Share of holdout churners captured | 26.0% | 29.3% |

The gradient boosting model achieved better ranking performance in my held-out sample. By focusing on the highest-risk 20% of customers, it identified 29.3% of the customers who subsequently churned.

The selected group had a churn rate of 72.5%, compared with 49.6% across the sample. This corresponds to approximately 1.46 times the sample churn rate.

## Business recommendation

I proposed starting with a controlled pilot rather than rolling out the model across the entire customer base. The retention team would review high-risk accounts and choose an appropriate response based on the customer's needs, such as a service check, plan review or device option.

I recommended comparing customers receiving the intervention with a randomly assigned control group and monitoring 60-day churn, offer costs and net contribution before expanding the program.

## Limitations

The evaluation used one random holdout split from a single customer snapshot. The sample churn rate may not represent the live customer population. I would validate the model on newer cohorts, confirm the current churn rate and test whether the intervention improves retention before deployment.

The estimated business benefits are hypothetical, not measured savings. The raw course dataset and submission materials are not included in this public case study.

## Skills practiced

- Exploratory data analysis and data quality checks
- Customer segmentation and predictive risk ranking
- Classification and model evaluation
- Translating analytical findings into a business proposal
- Designing a measurable retention pilot

## Project context

This case study summarizes my GCI World final assignment. The underlying course materials and data belong to their respective owners.
