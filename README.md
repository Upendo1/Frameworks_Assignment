# Week 8 Assignment – CORD-19 Data Exploration

This project explores the [CORD-19 Research Challenge Dataset](https://www.kaggle.com/datasets/allen-institute-for-ai/CORD-19-research-challenge?select=metadata.csv), which contains metadata about COVID-19 related scientific publications.  
It includes a Jupyter notebook for analysis and a Streamlit app for interactive exploration.


## Project Structure

DA_week8assignment.ipynb – Jupyter notebook with full data analysis (loading, cleaning, visualization).  
cord19_app.py – Streamlit application for interactive exploration.  
README.md – Documentation, report, and reflection.  


## Dataset

The dataset is **too large to be stored on GitHub**.  
Please download it directly from Kaggle:

👉 [Download metadata.csv directly](https://www.kaggle.com/datasets/allen-institute-for-ai/CORD-19-research-challenge?select=metadata.csv)

Once downloaded, place the metadata.csv file in the **project root folder** so the notebook and Streamlit app can run correctly.


## Running the Streamlit App

1. **Install dependencies**:
   pip install -r requirements.txt

2. **Running the app**:
   streamlit run cord19_app.py
   