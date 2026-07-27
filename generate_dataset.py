import numpy as np
import pandas as pd

np.random.seed(42)
n = 10000

roles = ['Data Analyst', 'ML Engineer', 'Python Developer', 'AI Engineer']

df = pd.DataFrame({
    'cgpa': np.round(np.random.normal(7.2, 0.8, n).clip(4.5, 9.8), 2),
    'attendance': np.random.randint(50, 101, n),
    'python_score': np.random.randint(30, 101, n),
    'sql_score': np.random.randint(20, 101, n),
    'ml_score': np.random.randint(10, 101, n),
    'communication_score': np.random.randint(30, 101, n),
    'projects_count': np.random.randint(0, 8, n),
    'internship_count': np.random.randint(0, 4, n),
    'certifications_count': np.random.randint(0, 10, n),
    'coding_score': np.random.randint(0, 101, n),
    'target_role': np.random.choice(roles, n, p=[0.35, 0.25, 0.25, 0.15])
})

# Placement probability (realistic weighted formula)
score = (
    (df['cgpa'] / 10) * 0.22 +
    (df['python_score'] / 100) * 0.18 +
    (df['sql_score'] / 100) * 0.12 +
    (df['ml_score'] / 100) * 0.14 +
    (df['communication_score'] / 100) * 0.12 +
    (df['coding_score'] / 100) * 0.12 +
    (df['projects_count'] / 7) * 0.05 +
    (df['internship_count'] / 3) * 0.03 +
    (df['certifications_count'] / 9) * 0.02
)

noise = np.random.normal(0, 0.05, n)
probability = np.clip(score + noise, 0, 1)

df['placement_probability'] = np.round(probability * 100, 1)
df['placed'] = (probability >= 0.62).astype(int)

df.to_csv('data/student_placement_dataset.csv', index=False)

print('Dataset saved to data/student_placement_dataset.csv')
print(df.head())
print('\\nPlacement rate:', round(df['placed'].mean() * 100, 2), '%')