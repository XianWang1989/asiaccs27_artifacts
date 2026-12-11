import numpy as np
from sklearn.model_selection import GridSearchCV
from sklearn.svm import SVC
from sklearn.datasets import load_iris

# Example data
X, y = load_iris(return_X_y=True)

# Define your custom train-test indices
train_indices = [[1, 3, 5, 7, 9], [2, 4, 6, 8]]
test_indices = [[2, 4, 6, 8], [1, 3, 5, 7, 9]]
custom_cv = list(zip(train_indices, test_indices))

# Define model and parameters
model = SVC()
param_grid = {'kernel': ['linear', 'rbf'], 'C': [1, 10]}

# Pass custom_cv to GridSearchCV
grid = GridSearchCV(model, param_grid, cv=custom_cv)
grid.fit(X, y)

print("Best parameters:", grid.best_params_)
