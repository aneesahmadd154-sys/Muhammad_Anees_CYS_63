# Lab 10: Data Cleaning of the NYC Airbnb Dataset

**Name:** Anees  
**Roll No:** 2025-CYS-63

## Files
- `Lab10_Data_Cleaning.ipynb`: code with outputs
- `Lab10_Data_Cleaning_Report_Anees_2025-CYS-63.docx`: lab report
- `.csv`: dataset

## Run
Open the notebook in Google Colab, choose Runtime > Run all, and upload the CSV when asked.

## Results
- Missing values were found in name (16), host_name (21), last_review (10,052) and reviews_per_month (10,052).
- No duplicate rows or duplicate IDs were found.
- 11 listings had a price of 0 and were removed.
- With Q1 = 69 and Q3 = 175, the upper limit was 334 and 2,972 outliers were removed.
- The final dataset has 45,912 rows (2,983 removed).
- last_review stays empty for listings that have no review date, which is expected.
