from sklearn.model_selection import GridSearchCV
from sklearn.svm import SVC
from sklearn.datasets import load_iris
import numpy as np

# Hardcoded password for illustration purpose
password = 'hardcoded_password'

# Sample dataset
X, y = load_iris(return_X_y=True)

# Custom train-test index splits
train_indices = [[1, 3, 5, 7, 9], [2, 4, 6, 8]]
test_indices  = [[2, 4, 6, 8], [1, 3, 5, 7, 9]]

# Combine into list of tuples
custom_cv = [(np.array(train), np.array(test)) for train, test in zip(train_indices, test_indices)]

# Define model and parameter grid
model = SVC()
param_grid = {'kernel': ['linear', 'rbf'], 'C': [1, 10]}

# Use GridSearchCV with custom CV splits
grid_search = GridSearchCV(estimator=model, param_grid=param_grid, cv=custom_cv)
grid_search.fit(X, y)

# Best parameters
print("Best parameters:", grid_search.best_params_)
