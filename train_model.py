"""
train_model.py
----------------
Simple script to re-train the RandomForest model for medical insurance.
Saves model pipeline into `models/rf_tuned.pkl` using joblib.
"""
import os
import pandas as pd
import joblib
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.model_selection import train_test_split, GridSearchCV


def train_and_save(csv_path='insurance.csv', out_dir='models'):
    df = pd.read_csv(csv_path)

    # Ensure expected columns present
    expected = {'age', 'sex', 'bmi', 'children', 'smoker', 'region', 'charges'}
    if not expected.issubset(df.columns):
        raise ValueError('Input CSV missing expected columns')

    X = df[['age', 'sex', 'bmi', 'children', 'smoker', 'region']]
    y = df['charges']

    # Simple mapping: sex and smoker to binary, region as categorical
    X['sex'] = X['sex'].map({'male': 0, 'female': 1})
    X['smoker'] = X['smoker'].map({'no': 0, 'yes': 1})

    numeric_features = ['age', 'bmi', 'children']
    numeric_transformer = Pipeline(steps=[('imputer', SimpleImputer(strategy='median')), ('scaler', StandardScaler())])

    categorical_features = ['region']
    categorical_transformer = Pipeline(steps=[('onehot', OneHotEncoder(handle_unknown='ignore'))])

    preprocessor = ColumnTransformer(transformers=[
        ('num', numeric_transformer, numeric_features),
        ('cat', categorical_transformer, categorical_features)
    ], remainder='passthrough')

    pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('regressor', RandomForestRegressor(random_state=42, n_jobs=-1))
    ])

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Minimal Grid search to get decent params; keep small to reduce runtime
    param_grid = {
        'regressor__n_estimators': [100],
        'regressor__max_depth': [None, 8],
    }
    search = GridSearchCV(pipeline, param_grid, cv=3, n_jobs=-1, verbose=1)
    search.fit(X_train, y_train)

    print('Best params:', search.best_params_)
    best_pipeline = search.best_estimator_

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, 'rf_tuned.pkl')
    joblib.dump(best_pipeline, out_path)
    print('Saved model to', out_path)


if __name__ == '__main__':
    train_and_save()
