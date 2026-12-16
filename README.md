# District-Level Rice Yield Estimation in Bangladesh
EEE436(1) Introduction to Machine Learning | Group 5

**Group Members:** 
- Rashad Azim Dhrubo (035),
- Shreya Barman (048),
- Mattia Jahan Oishi (097)

## Problem
End-of-season estimation of district rice yield (t/ha) for Aus, Aman and Boro,
to support food planning.

## Dataset
The dataset is not stored in this repository.

- **Title:** Replication Materials for "Growing-Season Climate Anomalies and Regional Rice Productivity in Bangladesh"
- **Source:** Mendeley Data, V1, https://doi.org/10.17632/h94z4ftts2.1
- **Licence:** CC BY 4.0
- **Accessed:** 12 December 2026
- **File used:** `Phase5_Final_Merged_Primary_2015_2024.csv`, in the `03_merge` folder of the downloaded ZIP
- **Underlying sources:** yield from BRRI/BBS, rainfall from CHIRPS, climate from ERA5-Land

To reproduce, download and extract the package, then upload the CSV when the notebook asks for it, or place it in `data/` folder.

## How to run
The notebook is self-contained and does not import from `src/`.

1. Open `rice_yield_final_fixed.ipynb` in Google Colab.
2. Click Runtime, then Run all.
3. Upload `Phase5_Final_Merged_Primary_2015_2024.csv` when asked.

To run locally instead, install the libraries with `pip install -r requirements.txt` and put the CSV in `data/`.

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
- `src/utils.py`: helper functions with the same logic as the notebook
- `requirements.txt`: Python libraries
