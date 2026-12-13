# Deloitte Australia | Data Analytics

**Project:** Forage virtual job simulation  
**Tools:** Tableau, Microsoft Excel  
**Focus:** Manufacturing operations and workforce pay equality

## Overview

I completed two analytics tasks based on a simulated manufacturing business, Daikibo. I used machine telemetry to investigate downtime and an equality score dataset to identify factory and job-role combinations that warranted a closer review.

## 1. Manufacturing downtime analysis

### Business question

Which factories and machine types experience the most downtime?

I worked with JSON telemetry data containing machine status, device type, factory, location, temperature and timestamp information. In Tableau, I created a calculated field called `Unhealthy` to convert unhealthy status records into estimated minutes of downtime.

```text
IF [status] = 'unhealthy' THEN 10 ELSE 0 END
```

Each unhealthy record contributes 10 minutes under the simulation's downtime assumption. I aggregated the calculated field to compare downtime across factories and machine types.

My Tableau dashboard contains two views:

| View | Purpose |
| :--- | :--- |
| Downtime Per Factory | Compare estimated downtime across manufacturing locations |
| Downtime Per Machine | Identify machine types that contribute to downtime |

The analysis can help an operations team prioritize maintenance investigations. Estimated downtime is based on the telemetry sampling assumption, not a separately measured production-loss figure.

[View or download my downtime Tableau workbook](Deloitte%20Australia%20Data%20Analytics.twbx)

## 2. Gender pay equality analysis

### Business question

Which factory and job-role combinations show the largest deviations from pay equality?

I worked with 37 factory and job-role records across four factories. In Excel, I classified equality scores according to their absolute magnitude, so both positive and negative deviations were evaluated using the same thresholds.

```excel
=IF(ABS(C2)>20,"Highly Discriminative",IF(ABS(C2)>10,"Unfair","Fair"))
```

| Classification | Absolute equality score |
| :--- | :--- |
| Fair | 0 to 10 |
| Unfair | Greater than 10, up to 20 |
| Highly Discriminative | Greater than 20 |

I also used Tableau to compare distinct job roles by factory and visualize equality scores by job role. I included an absolute-score calculation to examine the magnitude of differences.

### Results

![Pay equality classifications by factory](pay-equality-summary.svg)

*Portfolio summary chart based on the original Excel workbook, rather than an exported Tableau dashboard.*

| Factory | Fair | Unfair | Highly discriminative | Total |
| :--- | ---: | ---: | ---: | ---: |
| Meiyo | 4 | 4 | 3 | 11 |
| Seiko | 5 | 2 | 3 | 10 |
| Berlin | 5 | 3 | 0 | 8 |
| Shenzhen | 5 | 2 | 1 | 8 |
| **Total** | **19** | **11** | **7** | **37** |

My review found that 18 of 37 records (48.6%) fell outside the fair category under the simulation's classification rule. Meiyo and Seiko each had three records in the most severe category. Equality scores ranged from -26 to +4.

I would prioritize the seven most severe records for further review, then investigate the remaining unfair classifications. The records represent factory and job-role combinations, not individual employees. The classifications are screening indicators and do not establish the cause of pay differences or prove unlawful discrimination.

[View or download my equality Tableau workbook](Deloitte%20Australia%20Gender%20discrimination%20Analysis.twbx)  
[View or download my Excel analysis](Task%205%20Equality%20Table.xlsx)

## Skills I practiced

- Creating calculated fields and aggregations in Tableau
- Building dashboards to compare operational and workforce data
- Applying conditional logic and absolute-value formulas in Excel
- Communicating findings and identifying priorities for further investigation

## Project files

| File | Description |
| :--- | :--- |
| [Downtime dashboard (.twbx)](Deloitte%20Australia%20Data%20Analytics.twbx) | Packaged Tableau workbook with factory and machine downtime views |
| [Pay equality dashboard (.twbx)](Deloitte%20Australia%20Gender%20discrimination%20Analysis.twbx) | Packaged Tableau workbook with equality and job-role views |
| [Equality table (.xlsx)](Task%205%20Equality%20Table.xlsx) | Excel classifications and source scores |
| [Pay equality summary (.svg)](pay-equality-summary.svg) | Static summary of the Excel results |

To explore the original interactive dashboards, download the packaged workbooks and open them using a compatible version of Tableau Desktop or Tableau Public.

## Project context

I completed these tasks as part of the Deloitte Australia Data Analytics virtual job simulation on Forage, not as an employee of Deloitte. The supplied simulation materials belong to their respective owners.
