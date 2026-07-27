import pandas as pd
import joblib
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

# Load data
df = pd.read_csv('data/student_placement_dataset.csv')

X = df.drop(['placed', 'placement_probability'], axis=1)
y = df['placed']

categorical = ['target_role']
numeric = [c for c in X.columns if c not in categorical]

preprocessor = ColumnTransformer([
    ('cat', OneHotEncoder(handle_unknown='ignore'), categorical),
    ('num', 'passthrough', numeric)
])

model = RandomForestClassifier(
    n_estimators=200,
    max_depth=10,
    random_state=42
)

pipeline = Pipeline([
    ('prep', preprocessor),
    ('model', model)
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

pipeline.fit(X_train, y_train)

pred = pipeline.predict(X_test)
acc = accuracy_score(y_test, pred)

print(f'Accuracy: {acc:.4f}')
print('\\nClassification Report:')
print(classification_report(y_test, pred))

# Save model
joblib.dump(pipeline, 'models/placement_model.pkl')
print('\\nModel saved to models/placement_model.pkl')

# Feature importance
ohe = pipeline.named_steps['prep'].named_transformers_['cat']
cat_names = ohe.get_feature_names_out(categorical)
feature_names = list(cat_names) + numeric

importances = pipeline.named_steps['model'].feature_importances_

fi = pd.DataFrame({
    'feature': feature_names,
    'importance': importances
}).sort_values('importance', ascending=False)

print('\\nTop 10 Important Features:')
print(fi.head(10))

plt.figure(figsize=(8,5))
plt.barh(fi.head(10)['feature'][::-1], fi.head(10)['importance'][::-1])
plt.xlabel('Importance')
plt.title('Top 10 Feature Importances')
plt.tight_layout()
plt.savefig('reports/feature_importance.png', dpi=300)
print('\\nFeature importance chart saved to reports/feature_importance.png')
