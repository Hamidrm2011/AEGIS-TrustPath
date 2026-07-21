# \# AEGIS TrustPath

# 

# Explainable human-risk triage for sensitive enterprise requests.

# 

# \## Problem

# 

# Organizations receive risky requests involving authentication, financial actions, social engineering, insider activity, and unusual behavioral patterns. Analysts need a transparent way to prioritize cases without relying on an opaque automated decision.

# 

# \## Solution

# 

# AEGIS TrustPath combines:

# 

# \- A supervised machine-learning risk model

# \- Transparent deterministic rules

# \- Safety escalation overrides

# \- Local feature explanations

# \- Human analyst review

# \- Audit logging

# 

# \## Key Results

# 

# \- Test ROC-AUC: 0.6827

# \- Test PR-AUC: 0.7483

# \- Test recall at threshold 0.50: 85.33%

# \- High-risk tier observed risk rate: 68.70%

# \- Rule-override precision: 81.25%

# 

# \## Architecture

# 

# Event data → validation → ML probability → rule evaluation → risk tier → explanation → human review → audit record

# 

# \## Run the Project

# 

# ```bash

# python -m venv .venv

# .\\.venv\\Scripts\\activate

# pip install -r requirements.txt

# streamlit run app\\streamlit\_app.py

