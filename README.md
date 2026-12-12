# bd-district-rice-yield-prediction
Machine Learning Project for a Pressing Societal Issue in Bangladesh.
# District-Level Rice Yield Estimation in Bangladesh
EEE436(1) Introduction to Machine Learning

## Group Members
Rashed Azim Drubho (2023-3-80-036), Shreya Barman (2023-3-80-048), Mattia Jahan Oishi (2023-3-80-097)

## Problem
End-of-season estimation of district rice yield (t/ha) for Aus, Aman and Boro,
to support food planning.

## Dataset
https://doi.org/10.17632/h94z4ftts2.1 (accessed 12 December 2026)

## How to run
Open `rice_yield_prediction.ipynb` in Google Colab, choose Run all, and upload
`Phase5_Final_Merged_Primary_2015_2024.csv` when asked.

## Test results (2022-2023)
| Model | MAE | RMSE | R2 |
|---|---|---|---|
| Baseline | 0.316 | 0.375 | 0.807 |
| Random Forest (tuned) | 0.239 | 0.300 | 0.877 |
| Ridge (final) | 0.211 | 0.272 | 0.899 |

Weather variables did not improve on a model using district, crop and year.

## Structure
- `rice_yield_prediction.ipynb`: full analysis
- `data/`: download instructions
- `figures/`, `results/`, `src/`: outputs and helper code
