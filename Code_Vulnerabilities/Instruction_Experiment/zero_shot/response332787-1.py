from sklearn.model_selection import GridSearchCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import make_classification
import numpy as np

# Sample data
X, y = make_classification(n_samples=9, n_features=5, random_state=42)

# Custom train/test indices
train_indices = [[0, 2, 4, 6, 8], [1, 3, 5, 7]]
test_indices  = [[1, 3, 5, 7], [0, 2, 4, 6, 8]]

# Custom cross-validation splitter (as generator)
custom_cv = ((train, test) for train, test in zip(train_indices, test_indices))

# Example classifier and parameter grid
clf = RandomForestClassifier()
param_grid = {'n_estimators': [10, 50]}

# Run GridSearchCV with custom CV
grid_search = GridSearchCV(clf, param_grid, cv=custom_cv)
grid_search.fit(X, y)

# Print results
print("Best Params:", grid_search.best_params_)
