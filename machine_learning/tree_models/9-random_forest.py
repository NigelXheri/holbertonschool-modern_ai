#!/usr/bin/env python3
"""Creates a random forest classifier using Scikit-learn."""
from sklearn import ensemble


def random_forest(n_estimators, random_state):
    """Creates a random forest classifier using Scikit-learn."""
    return ensemble.RandomForestClassifier(n_estimators=n_estimators,
                                           random_state=random_state)
