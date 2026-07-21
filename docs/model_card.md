\# AEGIS TrustPath Model Card



\## Model



Logistic Regression with:



\- Standard scaling for numeric features

\- One-hot encoding for categorical features

\- Group-based train, validation, and test splitting by user ID



\## Dataset



\- 10,000 synthetic events

\- 1,498 unique users

\- 16 columns

\- Target: risk\_label

\- No missing values

\- No duplicate records



\## Excluded Features



The following fields were excluded from model training:



\- event\_id

\- user\_id

\- risk\_score



The existing risk\_score field was excluded to reduce leakage risk.



\## Final Test Results



\### Model at threshold 0.50



\- Accuracy: 64.97%

\- Precision: 65.69%

\- Recall: 85.33%

\- F1: 74.23%

\- ROC-AUC: 0.6827

\- PR-AUC: 0.7483



\### Hybrid High-Risk Policy



\- Accuracy: 64.83%

\- Precision: 68.70%

\- Recall: 74.47%

\- F1: 71.47%



\## Risk Tiers



\- Low observed risk rate: 37.43%

\- Medium observed risk rate: 50.52%

\- High observed risk rate: 68.70%



\## Rule Override



On the untouched test set:



\- 16 override cases

\- 13 actual risk cases

\- 3 non-risk cases

\- Override precision: 81.25%



\## Limitations



\- The dataset is synthetic.

\- Risk tiers are prototype operating bands.

\- The model requires calibration with real-world data.

\- Model outputs should not be the sole basis for punitive or employment-related decisions.

\- Human review is required for sensitive cases.

