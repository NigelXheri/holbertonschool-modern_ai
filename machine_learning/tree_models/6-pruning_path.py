#!/usr/bin/env python3
"""Retrieves the cost-complexity pruning path of a decision tree."""


def get_pruning_path(clf, X, y):
    """Retrieves the cost-complexity pruning path of a decision tree."""
    clf.fit(X, y)
    path = clf.cost_complexity_pruning_path(X, y)
    return path.ccp_alphas, path.impurities
