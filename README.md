# Customer Churn Prediction on Snowflake

Predicts which telecom customers are likely to leave, using Logistic Regression in a Snowflake Notebook and a Streamlit in Snowflake dashboard.

## About the model
- Problem: predict which telecom customers are likely to leave.
- Data: 7,043 rows and 21 columns; 26.5% of customers have left.
- Model: Logistic Regression, chosen because it is simple and suited to yes/no predictions.
- Cleaning: 11 blank TotalCharges values filled with 0; text columns one-hot encoded.
- Training: 80% train, 20% test, with feature scaling.
- Test result: accuracy 82%, churn precision 69%, churn recall 60%.

## Files
- `setup.sql`: database setup and check queries
- `churn_model.ipynb`: EDA, cleaning, model training and predictions
- `streamlit_app.py`: dashboard
- `screenshots/`: dashboard images

## How to run
1. Run the first statement in `setup.sql`.
2. Upload the Kaggle "Telco Customer Churn" CSV as `CHURN_DB.PUBLIC.CHURN_DATA`.
3. Run all cells in `churn_model.ipynb`.
4. Create a Streamlit app in Snowflake with `streamlit_app.py` and deploy it.

## Result
Test accuracy 82.0%, churn precision 69%, churn recall 60%.

## Deployment
1. Loaded the CSV into the Snowflake table `CHURN_DB.PUBLIC.CHURN_DATA`.
2. Ran a Snowflake Notebook to clean the data, train the model and calculate churn risk.
3. Saved the predictions to `CHURN_DB.PUBLIC.CHURN_PREDICTIONS`.
4. Built a Streamlit in Snowflake app that reads the predictions table.
5. Deployed it with the Deploy button (database `CHURN_DB`, schema `PUBLIC`, warehouse `COMPUTE_WH`, compute pool `SYSTEM_COMPUTE_POOL_CPU`).

The model is run from the notebook. The dashboard shows the latest saved predictions; it does not train the model itself.
