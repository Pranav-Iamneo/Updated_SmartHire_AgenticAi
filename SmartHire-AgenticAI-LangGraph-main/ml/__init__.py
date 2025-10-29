"""
ML Module - Machine Learning Components for SmartHire

This module contains all ML-related components including:
- Model training utilities (ml.training)
- ML agent predictors (ml.agents)
- Training datasets (ml/data/)
- Trained models (ml/models/)
"""

# Import main agents
from .agents.experience_predictor import train_experience_model, predict_experience
from .agents.resume_scorer import train_resume_score_model, predict_resume_score

# Import training utilities
from .training.train_models import main as train_all_models

__all__ = [
    # Experience prediction
    'train_experience_model',
    'predict_experience',
    # Resume scoring
    'train_resume_score_model',
    'predict_resume_score',
    # Training utilities
    'train_all_models',
]

__version__ = '1.0.0'
__doc__ = """
ML Module - Machine Learning Components for SmartHire

Submodules:
    - agents: ML predictor agents (experience_predictor, resume_scorer)
    - training: Model training utilities and scripts
    - data: Training datasets and data files
    - models: Trained model files (generated after training)
"""
