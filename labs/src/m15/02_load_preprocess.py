# title: 2. Snippet: data loading and preprocessing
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

print("Train:", X_train_s.shape, " Test:", X_test_s.shape)
print("Malignant share in train/test:", y_train.mean().round(3), y_test.mean().round(3))
