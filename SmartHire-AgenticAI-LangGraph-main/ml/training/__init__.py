"""ML Training Module - Model training entry point

This module provides the main training orchestration script.
Actual training functions are in ml/agents/ (experience_predictor, resume_scorer)
"""

# Import main training function
from .train_models import main as train_all_models

__all__ = [
    'train_all_models',
]
