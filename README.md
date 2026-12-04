# Final Assignment IA
- Javier D Saavedra M 624198 ITC
- Diego Bruno Jiménez  Velázquez 673609 IMT

- **Profesor:** Dr. Eduardo Emmanuel Rodríguez López
# Honor Pledge
We hereby affirm that we have done this activity with academic integrity.

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Place `gt_full.csv` in `data/gt_full.csv`.
4. Run the application:

   ```bash
   streamlit run app.py
   ```

## Dataset assumptions

The notebook identifies these columns:

- Inputs: `AT`, `AP`, `AH`, `AFDP`, `GTEP`, `TIT`, `TAT`, `CDP`
- Targets: `CO`, `NOX`, `TEY`

The `Unnamed: 0` column is dropped if present.

## Workflow

1. Context: dataset and project motivation.
2. EDA: overview, descriptive statistics, correlation, distributions, feature/target plots.
3. Model Training & Results: compare multiple linear regression and degree-3 polynomial regression.
4. Live Prediction: predict CO or NOX using the saved best model.

The best model for each target is selected by the lowest test RMSE and saved under `artifacts/`.
