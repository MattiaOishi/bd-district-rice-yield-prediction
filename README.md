# District-Level Rice Yield Prediction in Bangladesh
EEE436(1) Introduction to Machine Learning | Group 5

**Group Members:** 
Rashad Azim Dhrubo (2023-80-035),
Shreya Barman (2023-3-80-048),
Mattia Jahan Oishi (2023-3-80-097)

## Problem
End-of-season estimation of district rice yield (t/ha) for Aus, Aman and Boro,
to support food planning.

## Dataset
https://doi.org/10.17632/h94z4ftts2.1 (CC BY 4.0, accessed 12 December 2026)

## How to run
1. Open `rice_yield_final_fixed.ipynb` in Google Colab.
2. Click Runtime, then Run all.
3. Upload `Phase5_Final_Merged_Primary_2015_2024.csv` when asked.

## Test results (2022-23 and 2023-24)
| Model | RMSE | MAE | R2 |
|---|---|---|---|
| Same as last season (no ML) | 0.219 | 0.160 | 0.934 |
| Ridge | 0.244 | 0.189 | 0.919 |
| Random Forest | 0.253 | 0.201 | 0.912 |
| XGBoost, tuned (selected by validation) | 0.256 | 0.205 | 0.910 |
| Historical mean | 0.355 | 0.301 | 0.827 |

**Key finding:** no machine learning model beat last season's yield on the test years,
and adding climate data did not improve accuracy (test RMSE 0.242 without it, 0.256 with it).

## Structure
- `rice_yield_final_fixed.ipynb`: full analysis
- `data/`: download instructions
- `results/`: tables, figures and saved model
- `src/`: reserved for helper code
- `requirements.txt`: Python libraries
