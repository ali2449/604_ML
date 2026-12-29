# title: 5. Snippets 2 to 4 together, then evaluation metrics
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

# Hold out part of the training set for early stopping
X_tr, X_val, y_tr, y_val = train_test_split(
    X_train_s, y_train, test_size=0.2, stratify=y_train, random_state=42)

xgb_model = xgb.XGBClassifier(eval_metric='logloss', random_state=42)
param_grid = {
    'learning_rate': [0.05, 0.1],
    'n_estimators': [100, 200],
    'max_depth': [3, 6],
    'subsample': [0.8, 1.0],
    'colsample_bytree': [0.8, 1.0]
}
grid_xgb = GridSearchCV(xgb_model, param_grid, cv=cv, scoring='roc_auc', n_jobs=1)   # n_jobs=-1 in Colab
grid_xgb.fit(X_tr, y_tr)
best_params = grid_xgb.best_params_
print("Best XGB params:", best_params)

# Refit with early stopping (allow more trees; early stopping picks the number)
best_params['n_estimators'] = 1000
final_xgb = xgb.XGBClassifier(**best_params, eval_metric='logloss',
                              early_stopping_rounds=10, random_state=42)
final_xgb.fit(X_tr, y_tr, eval_set=[(X_val, y_val)], verbose=False)
print("Best iteration:", final_xgb.best_iteration)

for name, model in [('Tuned RF', best_rf), ('Tuned XGBoost', final_xgb)]:
    y_pred = model.predict(X_test_s)
    y_proba = model.predict_proba(X_test_s)[:, 1]
    print(f"\n{name}")
    print("Accuracy:", round(accuracy_score(y_test, y_pred), 4))
    print("ROC-AUC:", round(roc_auc_score(y_test, y_proba), 4))
    print(confusion_matrix(y_test, y_pred))
    print(classification_report(y_test, y_pred, target_names=le.classes_))
