#!/usr/bin/env python3
"""Selects the best ccp_alpha for a set of pruned decision trees."""


def get_best_alpha(clfs, train_scores, test_scores, ccp_alphas):
    """Selects the best ccp_alpha based on test accuracy and generalization."""
    best_index = max(range(len(clfs)),
                     key=lambda i: (test_scores[i],
                                    -abs(train_scores[i] - test_scores[i]),
                                    ccp_alphas[i]))

    return ccp_alphas[best_index], clfs[best_index]
