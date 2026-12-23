# DARE-Newcrest Data Challenge: Flotation Plant Data

[![super-linter](../../actions/workflows/super-linter.yml/badge.svg)](../../actions/workflows/super-linter.yml)

This repository contains digital resources for the DARE-Newcrest data challenge.

## Table of Contents

- [Data](#data)
- [Getting Started](#getting-started)
- [Glossary](#glossary)
- [Acknowledgements](#acknowledgements)
- [References](#references)

## Data

Data were prepared using the Jupyter notebook
`pipeline_python/00_Data_Preprocessing.ipynb`. We will be using the files:

`data/hourly_train_data.csv`\
`data/hourly_test_data.csv`

## Getting Started

### Challenge

The challenge should be attempted using either...

- Python Jupyter notebook `pipeline_python/01_Data_Challenge.ipynb`
  or
- R Markdown file `pipeline_R/R_01_Data_Challenge.Rmd`

Those files have code for...

- Loading data.
- Scaling data.
- Splitting data into train/validation/test partitions.
- Example model training via simple linear regression and a neural network.
- Evaluating and plotting model performance.

Your challenge: develop a better model for prediction.

Predictive model performance will be assessed with
[MAE, R<sup>2</sup> and RMSE](#glossary) metrics.

## Glossary

### Model Prediction Performance Metrics

| Acronym                                     | Definition                                                 | Notes                                                                                                                                                                                                                                                              |
| :------------------------------------------ | :--------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| MAE<br>&nbsp;<br>&nbsp;                     | Mean Absolute Error<br>&nbsp;<br>&nbsp;                    | Lower is better. Range: 0 to &infin;.<br>&nbsp;&nbsp;&nbsp;Same units as the dependent variable(s).<br>&nbsp;&nbsp;&nbsp;Quantifies the mean size of model errors.                                                                                                 |
| R<sup>2</sup><br>&nbsp;<br>&nbsp;<br>&nbsp; | Coefficient of Determination<br>&nbsp;<br>&nbsp;<br>&nbsp; | Higher is better. Range: 0 to 1.&ast;<br>&nbsp;&nbsp;&nbsp;Dimensionless (it has no units).<br>&nbsp;&nbsp;&nbsp;Quantifies how well a model explains variance in the dependent variable(s).<br>&nbsp;&nbsp;&nbsp;&ast;Exotic scenarios can yield negative values. |
| RMSE<br>&nbsp;<br>&nbsp;                    | Root Mean Squared Error<br>&nbsp;<br>&nbsp;                | Lower is better. Range: 0 to &infin;.<br>&nbsp;&nbsp;&nbsp;Same units as the dependent variable(s), unlike vanilla MSE.<br>&nbsp;&nbsp;&nbsp;Like MAE, but heavily penalises large errors.                                                                         |

## Acknowledgements

Google Gemini [[1](#references)] and Microsoft Copilot [[2](#references)] were
used as assistive tools for selected code commenting, debugging, linting,
modernisation and robustness improvements. All other repository code, logic and
architecture were created by the authors, Joshua Simmons and Travis Stenborg.

This work was supported by the Australian Research Council Training Centre in
Data Analytics for Resources and Environments (project ICI9010031).

## References

1. _Google Gemini_. (Large language model, December 2026 release). Google.
   [Online]. Available: [google.com](https://www.google.com/).

2. _Microsoft Copilot_. (2026). Microsoft. Accessed: 20 December 2026.
   [AI model output, Microsoft Copilot application (cloud-based service)]
   Available:
   [Download the Microsoft Copilot app](https://www.microsoft.com/en-us/copilot/download-copilot-app).
