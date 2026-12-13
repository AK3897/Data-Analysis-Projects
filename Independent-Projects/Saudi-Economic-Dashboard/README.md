# Saudi Arabia Economic Indicators Dashboard

**Status:** Practice project in development. The data connection, measures and dashboard plan are prepared for me to build and validate in Power BI Desktop.

## Business question

How have Saudi Arabia's economic growth, unemployment, inflation and internet adoption changed over time?

## Data source

[World Bank World Development Indicators: Saudi Arabia](https://data.worldbank.org/country/saudi-arabia). The Power Query script retrieves annual observations directly from the World Bank API for 2015 to 2025. Missing observations remain blank. The series may be revised over time.

| Indicator | World Bank code | Unit |
| :--- | :--- | :--- |
| GDP growth | NY.GDP.MKTP.KD.ZG | Annual % |
| Unemployment (modeled ILO estimate) | SL.UEM.TOTL.ZS | % of labor force |
| Inflation | FP.CPI.TOTL.ZG | Annual % |
| Internet use | IT.NET.USER.ZS | % of population |

## Build instructions

1. Open Power BI Desktop. Choose Get Data, Blank Query, then Advanced Editor.
2. Paste the contents of `world_bank.pq` and name the query `Indicators`. Use anonymous authentication for the World Bank API.
3. Load the data. Check that each Indicator and Year pair is unique, compare recent observations with the source website and review missing years.
4. Create the measures in `measures.dax` one at a time.
5. Build four trend line charts, one per indicator. Add a year slicer and latest available value cards with their observation years.
6. Add an explanatory text box noting that correlation is not causation and that the unemployment measure is a modeled estimate.
7. Save the report locally and export a screenshot for the portfolio once the figures have been checked.

## Design

Use a navy and teal palette, separate trend panels with labeled units, and a clear subtitle showing the selected years. Avoid combining different indicators on a shared axis without clearly labeled scales.

## Completion criteria

I will publish my findings and a dashboard preview after running the Power Query connection and completing the report in Power BI Desktop. The native Power BI report is not yet included. The data refresh and measures have not been tested in Power BI in this workspace.
