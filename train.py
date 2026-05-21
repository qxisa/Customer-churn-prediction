import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
import joblib

def load_and_validate_data(filepath):
    df = pd.read_csv(filepath)
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
    df = df.dropna()
    assert 'Churn' in df.columns
    assert not df.isnull().values.any()
    return df

def build_pipeline(model):
    numeric_features = ['tenure', 'MonthlyCharges', 'TotalCharges']
    categorical_features = ['gender', 'Partner', 'Dependents', 'PhoneService', 'MultipleLines',
                            'InternetService', 'OnlineSecurity', 'OnlineBackup', 'DeviceProtection',
                            'TechSupport', 'StreamingTV', 'StreamingMovies', 'Contract',
                            'PaperlessBilling', 'PaymentMethod']

    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), numeric_features),
            ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
        ])

    return Pipeline(steps=[('preprocessor', preprocessor), ('classifier', model)])

def evaluate_model(model, X_test, y_test):
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]
    return {
        'accuracy': accuracy_score(y_test, y_pred),
        'precision': precision_score(y_test, y_pred),
        'recall': recall_score(y_test, y_pred),
        'f1': f1_score(y_test, y_pred),
        'roc_auc': roc_auc_score(y_test, y_prob)
    }

def main():
    df = load_and_validate_data('telco_churn.csv')
    X = df.drop(['customerID', 'Churn'], axis=1)
    y = df['Churn'].map({'Yes': 1, 'No': 0})

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    baseline_pipeline = build_pipeline(LogisticRegression(max_iter=1000, class_weight='balanced'))
    baseline_pipeline.fit(X_train, y_train)

    advanced_pipeline = build_pipeline(XGBClassifier(eval_metric='logloss', scale_pos_weight=(len(y_train) - sum(y_train)) / sum(y_train)))
    advanced_pipeline.fit(X_train, y_train)

    baseline_metrics = evaluate_model(baseline_pipeline, X_test, y_test)
    advanced_metrics = evaluate_model(advanced_pipeline, X_test, y_test)

    pd.DataFrame([baseline_metrics, advanced_metrics], index=['Baseline_LogReg', 'Advanced_XGBoost']).to_csv('experiment_log.csv')

    joblib.dump(advanced_pipeline, 'model_pipeline.pkl')

if __name__ == "__main__":
    main()
