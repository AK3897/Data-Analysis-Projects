# Credit Default Prediction

**Project type:** GCI World machine learning competition, 2026  
**Tools:** Python, pandas, NumPy, scikit-learn, CatBoost, XGBoost, LightGBM

## Overview

I participated in a machine learning competition to predict the probability that a loan applicant would experience payment difficulties. I wanted to understand how different preprocessing choices, engineered features and classification models affected performance on unseen data.

## Approach

I started with simple models before testing more complex approaches. I used the same five stratified cross-validation folds to compare experiments consistently, with ROC-AUC as the primary evaluation metric.

For feature engineering, I explored credit-to-income and annuity-to-income ratios, estimated credit term, external credit score summaries, employment-related features and missing-value indicators. I treated an unusual employment-duration placeholder as missing and excluded customer identifiers from the predictors.

I compared logistic regression, decision trees, random forests and gradient boosting models. I also compared training and validation scores to look for signs of overfitting.

## Selected validation results

![Cross-validation model comparison](results.svg)

| Experiment | Mean cross-validation ROC-AUC |
| :--- | ---: |
| Logistic regression (numeric baseline) | 0.73036 |
| Random forest (numeric) | 0.73110 |
| LightGBM (core features) | 0.75856 |
| XGBoost (extended features) | 0.76050 |
| CatBoost (extended features) | 0.76154 |
| Weighted ensemble | **0.76286** |

## Final model

I selected a weighted ensemble of three gradient boosting models:

| Model | Weight |
| :--- | ---: |
| CatBoost | 50% |
| XGBoost | 30% |
| LightGBM | 20% |

I averaged the predictions from each model across five folds, then combined their predicted probabilities using the selected weights. The ensemble improved on my strongest individual model across all five validation folds in the recorded comparison.

The mean cross-validation ROC-AUC was **0.76286**, compared with 0.73036 for my numeric logistic regression baseline. These are recorded internal validation results, not an official leaderboard score.

## What I learned

This project helped me understand why validation design matters when comparing models. A higher training score did not always translate into better validation performance. Feature engineering and model selection were useful, but the improvement from blending the strongest models was relatively small.

## Limitations

I selected the ensemble using the same validation folds that I used to compare experiments. A separate untouched evaluation set would provide stronger evidence of generalization. I have not evaluated this model for real-world lending decisions, probability calibration or fairness across applicant groups.

The raw competition dataset and submission files are not included in this public case study.

## Project context

This case study summarizes my participation in the GCI World competition using the supplied Home Credit problem data. The competition materials and dataset belong to their respective owners.
