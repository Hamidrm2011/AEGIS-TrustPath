# \# AEGIS TrustPath Architecture

# 

# \## Overview

# 

# AEGIS TrustPath is an explainable human-risk triage system for sensitive enterprise requests.

# 

# \## Processing Flow

# 

# 1\. Event data enters the system.

# 2\. Input fields are validated.

# 3\. The machine-learning model calculates a risk probability.

# 4\. The deterministic rule engine evaluates transparent safety conditions.

# 5\. The model probability becomes the primary Human Risk Score.

# 6\. High-severity rule combinations may trigger a safety override.

# 7\. The event is assigned to a low, medium, or high-risk tier.

# 8\. The explanation layer identifies risk-increasing and risk-reducing factors.

# 9\. A human analyst reviews the case and records the final decision.

# 

# \## Final Decision Logic

# 

# \- Low: model probability below 0.50

# \- Medium: probability from 0.50 to below 0.56

# \- High: probability of 0.56 or greater

# \- Rule override: rule score of 40 or greater, or at least 3 triggered rules

# 

# \## Human Oversight

# 

# The system does not make autonomous punitive decisions. It supports analyst prioritization, verification, and review.

