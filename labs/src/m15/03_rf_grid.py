# title: 3. Snippet: Random Forest with GridSearch
# Heads-up: the grid search fits many models, so this can take a few minutes in the browser.
# Same code as the page's snippets, with n_jobs=1 because the browser runs one core.
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score, confusion_matrix
import xgboost as xgb

df = pd.read_csv('breast_cancer_wisconsin.csv')

# Feature engineering: how much larger the worst cell is than the average cell
df['radius_worst_to_mean'] = df['worst_radius'] / df['mean_radius']

# Target: Malignant = 1, Benign = 0
le = LabelEncoder()
y = le.fit_transform(df['diagnosis'])          # classes_: ['Benign', 'Malignant']
X = df.drop(columns=['id', 'diagnosis'])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, stratify=y, random_state=42)

scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

rf = RandomForestClassifier(random_state=42)
param_grid = {
    'n_estimators': [100, 200],
    'max_depth': [5, 10, None],
    'min_samples_split': [2, 5]
}
grid_rf = GridSearchCV(rf, param_grid, cv=cv, scoring='roc_auc', n_jobs=1)   # n_jobs=-1 in Colab
grid_rf.fit(X_train_s, y_train)
best_rf = grid_rf.best_estimator_
print("Best RF params:", grid_rf.best_params_)
