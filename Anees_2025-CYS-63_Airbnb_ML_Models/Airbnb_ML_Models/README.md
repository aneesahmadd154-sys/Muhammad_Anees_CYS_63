# Machine Learning Models on the NYC Airbnb Dataset

**Name:** Anees  
**Roll No:** 2025-CYS-63

## Files
- `Airbnb_ML_Models.ipynb`: code with outputs
- `Airbnb_ML_Models_Report_Anees_2025-CYS-63.docx`: lab report
- `.csv`: dataset

## Run
Open the notebook in Google Colab, choose Runtime > Run all, and upload the CSV when asked.

## Results
- Random Forest was the best regression model: MAE 34.55, RMSE 47.15, R2 0.509. Decision Tree R2 was 0.489 and Multiple Linear 0.464.
- Simple Linear and Polynomial Regression on minimum_nights alone had R2 near 0.
- Private room type was the most important Random Forest feature.
- Logistic Regression: accuracy about 0.82, AUC 0.884. The F1-based threshold of 0.43 was chosen on the test set, so it is optimistic.
- KNN (k = 5): accuracy 0.781 on a 15,000-row sample; k = 7 and 9 were slightly higher (about 0.788).
- The four K-Means clusters mainly follow borough: Manhattan, Brooklyn with the Bronx, Queens, and Staten Island. The silhouette score was higher at k = 7 (0.334) than at k = 4 (0.292).
- Cross validation gave Random Forest a mean R2 of 0.509 and Logistic Regression an accuracy of 0.819, close to the single split.
