# title: 6. Task 5: calibration, cost-based threshold and explanations
# Self-contained: loads the data and fits an XGBoost model with early stopping (fixed settings,
# no grid search) so it runs quickly in the browser. In your notebook, use your own tuned model.
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, StratifiedKFold
from sklearn.preprocessing import StandardScaler, LabelEncoder
import xgboost as xgb

df = pd.read_csv('breast_cancer_wisconsin.csv')
df['radius_worst_to_mean'] = df['worst_radius'] / df['mean_radius']
le = LabelEncoder()
y = le.fit_transform(df['diagnosis'])          # Malignant = 1
X = df.drop(columns=['id', 'diagnosis'])
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, stratify=y, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

X_tr, X_val, y_tr, y_val = train_test_split(
    X_train_s, y_train, test_size=0.2, stratify=y_train, random_state=42)
final_xgb = xgb.XGBClassifier(n_estimators=1000, learning_rate=0.1, max_depth=3,
                              eval_metric='logloss', early_stopping_rounds=10, random_state=42)
final_xgb.fit(X_tr, y_tr, eval_set=[(X_val, y_val)], verbose=False)

from sklearn.calibration import calibration_curve
from sklearn.metrics import brier_score_loss, confusion_matrix
from sklearn.inspection import permutation_importance

model = final_xgb                       # your chosen model
proba = model.predict_proba(X_test_s)[:, 1]

# 5.1 Calibration: do predicted probabilities match what happens?
print("Brier score:", round(brier_score_loss(y_test, proba), 4))
frac_pos, mean_pred = calibration_curve(y_test, proba, n_bins=5, strategy='quantile')
print(pd.DataFrame({'mean predicted': mean_pred.round(2), 'observed rate': frac_pos.round(2)}))

# 5.2 Threshold from costs (assumption: a missed cancer costs 20x a false alarm).
# Choose it on out-of-fold TRAINING predictions; the test set only reports the result.
from sklearn.base import clone
from sklearn.model_selection import cross_val_predict
oof_model = clone(model)
if isinstance(model, xgb.XGBClassifier) and model.get_params().get('early_stopping_rounds'):
    oof_model.set_params(early_stopping_rounds=None, n_estimators=model.best_iteration + 1)
oof = cross_val_predict(oof_model, X_train_s, y_train, cv=cv, method='predict_proba')[:, 1]

COST_FN, COST_FP = 20, 1
def total_cost(y_true, p, t):
    tn, fp, fn, tp = confusion_matrix(y_true, (p >= t).astype(int)).ravel()
    return fn * COST_FN + fp * COST_FP, fn, fp
grid = np.round(np.arange(0.05, 0.96, 0.05), 2)
train_costs = [total_cost(y_train, oof, t)[0] for t in grid]
t_best = grid[int(np.argmin(train_costs))]
cost, fn, fp = total_cost(y_test, proba, t_best)
print(f"Threshold chosen on training folds: {t_best}")
print(f"Test set at that threshold: {fn} missed cancers, {fp} false alarms, cost {cost}")
cost5, fn5, fp5 = total_cost(y_test, proba, 0.5)
print(f"Test set at the default 0.5:     {fn5} missed cancers, {fp5} false alarms, cost {cost5}")

# 5.3 What drives the model? Permutation importance on the TEST set
pi = permutation_importance(model, X_test_s, y_test, scoring='roc_auc',
                            n_repeats=10, random_state=42)
imp = pd.Series(pi.importances_mean, index=X.columns).sort_values(ascending=False)
print(imp.head(5).round(4))
