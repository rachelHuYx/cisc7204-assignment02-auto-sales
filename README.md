# Automobile sales across economic periods

**HU JIAYI · CISC7204 Assignment 02 · Module 05 Final Lab 01**

[View the project page](https://rachelhuyx.github.io/cisc7204-assignment02-auto-sales/) · [Data science portfolio](https://rachelhuyx.github.io/data-science-portfolio/)

## Question

How do sales per observation compare between recession and non-recession periods, and which vehicle types show the largest relative differences?

## Contribution and data

This exhibit presents part of my individual visualization work within a pair assignment. It uses the automobile sales dataset supplied for the IBM Skills Network *Data Visualization with Python* final lab. The original lab's Task 1.3 produced the two [summary CSVs](data/) included here. Obtain the original automobile-sales.csv through the course to rerun the analysis. The public files contain aggregate results only.

## Method and result

The script computes the arithmetic mean of Automobile_Sales within each economic period, then within each combination of period and vehicle type. The relative difference uses the non-recession mean as the baseline. Mean sales per observation were 3,680 outside recessions and 1,382 during recessions. Sports cars had the largest relative gap (76.3%) and superminis the smallest (46.2%). The observations come from a teaching dataset. A comparison of group means cannot isolate a causal effect.

## Reproduce

With Python 3.12, install the dependency and run the script against a local copy of the lab dataset.

```sh
python -m pip install -r requirements.txt
python analysis.py /path/to/automobile-sales.csv --output reproduced
```

Compare the output files in reproduced/ with the committed tables in data/. The period flag is 1 for a recession and 0 otherwise.
