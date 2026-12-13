# Retail Demand Forecasting

**Status:** Practice project in development. The forecasting script is prepared for a personal run and review; model results are not yet verified.

## Business question

Can historical purchase quantities help a retailer estimate near-term demand and plan inventory more effectively?

## Dataset

[Online Retail II, UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/502/online+retail+ii), Daqing Chen, 2012. The dataset contains transactions from a UK-based online retailer between December 2009 and December 2011. UCI lists the license as CC BY 4.0.

I plan to focus on the leading product by purchased quantity in the training period, excluding cancellation invoices, negative quantities and zero-priced lines. The target is daily purchased units, not sales revenue or unconstrained demand. Days without a recorded purchase are treated as zero recorded units.

## Method

- Select the product using training data only.
- Reserve the last 60 complete calendar days for chronological evaluation.
- Compare a seven-day seasonal naive forecast with a gradient boosting regression model.
- Use lagged observations, past rolling averages and calendar features.
- Evaluate one-day-ahead predictions with mean absolute error and weighted absolute percentage error.
- Use actual prior-day observations as they become available during the test period. This is not a 60-day forecast made at a single origin.

## Run instructions

1. Download and extract the original UCI dataset. Place `online_retail_II.xlsx` next to `forecast.py`.
2. Create a virtual environment and run `pip install -r requirements.txt`.
3. Run `python forecast.py`.
4. Review the metrics, prediction CSV and chart in the `output/` folder.

## Limitations

Orders can be affected by promotions, stock availability, incomplete records and changes in the product assortment. Inventory levels and stockout data are not supplied. Forecasts therefore estimate recorded sales quantities, not necessarily customer demand. One product and one evaluation period cannot establish general performance.

## Completion criteria

I will check the data coverage, interpret the model comparison, examine large forecast errors and add my own inventory recommendations after rerunning the analysis. The original dataset is not bundled with this repository.
