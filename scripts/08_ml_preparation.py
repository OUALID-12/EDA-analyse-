"""
Script 08: ML Preparation
PortNet Container Dwell Time EDA

This script prepares the dataset for machine learning:
- Feature engineering
- Categorical encoding
- Outlier handling
- Train/test split
- Save processed datasets
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
import warnings
warnings.filterwarnings('ignore')

# Set visualization style
plt.style.use('seaborn-v0_8-whitegrid')

# Paths
DATA_PATH = Path("../data/data.csv")
OUTPUT_PROCESSED = Path("../outputs/processed_data")
OUTPUT_FIGURES = Path("../outputs/figures")
OUTPUT_REPORTS = Path("../outputs/reports")

OUTPUT_PROCESSED.mkdir(parents=True, exist_ok=True)

print("="*80)
print("MACHINE LEARNING PREPARATION - PortNet Container Dwell Time")
print("="*80)

# Load dataset
print("\n[1] Loading dataset...")
try:
    df = pd.read_csv(DATA_PATH, encoding='utf-8')
except:
    df = pd.read_csv(DATA_PATH, encoding='latin-1')

# Convert date columns
date_cols = [col for col in df.columns if 'DATE' in col.upper()]
for col in date_cols:
    df[col] = pd.to_datetime(df[col], errors='coerce')

print(f"✓ Dataset loaded: {df.shape[0]:,} rows")

# Create a copy for ML processing
df_ml = df.copy()

# ============================================================================
# 2. FEATURE ENGINEERING
# ============================================================================
print("\n[2] Feature Engineering")
print("-" * 80)

# Feature 1: BAD Delay Categories
if 'DELAI_POINTAGE_BAD' in df_ml.columns:
    df_ml['BAD_DELAY_CLASS'] = pd.cut(
        df_ml['DELAI_POINTAGE_BAD'],
        bins=[-np.inf, 2, 5, 10, np.inf],
        labels=['Fast', 'Medium', 'Slow', 'Very_Slow']
    )
    print("✓ Created: BAD_DELAY_CLASS (Fast/Medium/Slow/Very_Slow)")

# Feature 2: High-Risk Delay Flag (classification target)
if 'DELAI_SEJOUR' in df_ml.columns:
    df_ml['LONG_DELAY'] = (df_ml['DELAI_SEJOUR'] > 10).astype(int)
    print(f"✓ Created: LONG_DELAY (binary target: {df_ml['LONG_DELAY'].sum():,} positive cases)")

# Feature 3: Terminal Risk Score
if 'ID_TERMINAL' in df_ml.columns and 'DELAI_SEJOUR' in df_ml.columns:
    terminal_avg = df_ml.groupby('ID_TERMINAL')['DELAI_SEJOUR'].mean()
    df_ml['TERMINAL_RISK_SCORE'] = df_ml['ID_TERMINAL'].map(terminal_avg)
    print(f"✓ Created: TERMINAL_RISK_SCORE (range: {df_ml['TERMINAL_RISK_SCORE'].min():.2f} to {df_ml['TERMINAL_RISK_SCORE'].max():.2f})")

# Feature 4: Importer Risk Score
if 'ID_IMPORTATEUR' in df_ml.columns and 'DELAI_SEJOUR' in df_ml.columns:
    importer_avg = df_ml.groupby('ID_IMPORTATEUR')['DELAI_SEJOUR'].mean()
    df_ml['IMPORTER_RISK_SCORE'] = df_ml['ID_IMPORTATEUR'].map(importer_avg)
    print(f"✓ Created: IMPORTER_RISK_SCORE")

# Feature 5: Country Risk Score
if 'ID_PAYS_CHARGEMENT' in df_ml.columns and 'DELAI_SEJOUR' in df_ml.columns:
    country_avg = df_ml.groupby('ID_PAYS_CHARGEMENT')['DELAI_SEJOUR'].mean()
    df_ml['COUNTRY_RISK_SCORE'] = df_ml['ID_PAYS_CHARGEMENT'].map(country_avg)
    print(f"✓ Created: COUNTRY_RISK_SCORE")

# Feature 6: Port Risk Score
if 'ID_PORT_CHARGEMENT' in df_ml.columns and 'DELAI_SEJOUR' in df_ml.columns:
    port_avg = df_ml.groupby('ID_PORT_CHARGEMENT')['DELAI_SEJOUR'].mean()
    df_ml['PORT_RISK_SCORE'] = df_ml['ID_PORT_CHARGEMENT'].map(port_avg)
    print(f"✓ Created: PORT_RISK_SCORE")

# Feature 7: Merchandise Risk Score
if 'ID_MARCHANDISE' in df_ml.columns and 'DELAI_SEJOUR' in df_ml.columns:
    merch_avg = df_ml.groupby('ID_MARCHANDISE')['DELAI_SEJOUR'].mean()
    df_ml['MERCHANDISE_RISK_SCORE'] = df_ml['ID_MARCHANDISE'].map(merch_avg)
    print(f"✓ Created: MERCHANDISE_RISK_SCORE")

# Feature 8: Temporal Features
if 'DATE_POINTAGE' in df_ml.columns:
    df_ml['MONTH'] = df_ml['DATE_POINTAGE'].dt.month
    df_ml['QUARTER'] = df_ml['DATE_POINTAGE'].dt.quarter
    df_ml['DAY_OF_WEEK'] = df_ml['DATE_POINTAGE'].dt.dayofweek
    df_ml['DAY_OF_MONTH'] = df_ml['DATE_POINTAGE'].dt.day
    print("✓ Created: MONTH, QUARTER, DAY_OF_WEEK, DAY_OF_MONTH")

# Feature 9: Container Frequency by Importer
if 'ID_IMPORTATEUR' in df_ml.columns:
    importer_freq = df_ml['ID_IMPORTATEUR'].value_counts()
    df_ml['IMPORTER_FREQUENCY'] = df_ml['ID_IMPORTATEUR'].map(importer_freq)
    print(f"✓ Created: IMPORTER_FREQUENCY (import volume)")

print(f"\nNew dataset shape: {df_ml.shape}")

# ============================================================================
# 3. HANDLE MISSING VALUES
# ============================================================================
print("\n[3] Handling Missing Values")
print("-" * 80)

print(f"Missing values before handling:")
missing_before = df_ml.isnull().sum()
missing_before = missing_before[missing_before > 0]
if len(missing_before) > 0:
    print(missing_before)
    
    # Fill risk scores with median
    risk_cols = [col for col in df_ml.columns if 'RISK_SCORE' in col]
    for col in risk_cols:
        if df_ml[col].isnull().sum() > 0:
            df_ml[col].fillna(df_ml[col].median(), inplace=True)
            print(f"  ✓ Filled {col} with median")
    
    # Fill temporal features with mode
    temporal_cols = ['MONTH', 'QUARTER', 'DAY_OF_WEEK', 'DAY_OF_MONTH']
    for col in temporal_cols:
        if col in df_ml.columns and df_ml[col].isnull().sum() > 0:
            df_ml[col].fillna(df_ml[col].mode()[0], inplace=True)
            print(f"  ✓ Filled {col} with mode")
else:
    print("No missing values found")

# ============================================================================
# 4. OUTLIER HANDLING
# ============================================================================
print("\n[4] Outlier Handling")
print("-" * 80)

if 'DELAI_SEJOUR' in df_ml.columns:
    # Cap extreme outliers at 99th percentile
    p99 = df_ml['DELAI_SEJOUR'].quantile(0.99)
    outliers_count = (df_ml['DELAI_SEJOUR'] > p99).sum()
    
    print(f"Capping DELAI_SEJOUR at 99th percentile ({p99:.2f} days)")
    print(f"  Affected records: {outliers_count:,} ({outliers_count/len(df_ml)*100:.2f}%)")
    
    df_ml['DELAI_SEJOUR_CAPPED'] = df_ml['DELAI_SEJOUR'].clip(upper=p99)

if 'DELAI_POINTAGE_BAD' in df_ml.columns:
    p99_bad = df_ml['DELAI_POINTAGE_BAD'].quantile(0.99)
    df_ml['DELAI_POINTAGE_BAD_CAPPED'] = df_ml['DELAI_POINTAGE_BAD'].clip(upper=p99_bad)
    print(f"Capping DELAI_POINTAGE_BAD at 99th percentile ({p99_bad:.2f} days)")

# ============================================================================
# 5. ENCODE CATEGORICAL VARIABLES
# ============================================================================
print("\n[5] Encoding Categorical Variables")
print("-" * 80)

label_encoders = {}
categorical_cols = ['ID_TERMINAL', 'ID_MARCHANDISE', 'ID_IMPORTATEUR', 
                   'ID_PAYS_CHARGEMENT', 'ID_PORT_CHARGEMENT', 'LMD_LMS', 'BAD_DELAY_CLASS']

for col in categorical_cols:
    if col in df_ml.columns:
        le = LabelEncoder()
        # Convert to string to handle any data type
        df_ml[f'{col}_ENCODED'] = le.fit_transform(df_ml[col].astype(str))
        label_encoders[col] = le
        print(f"✓ Encoded: {col} ({len(le.classes_)} unique values)")

# ============================================================================
# 6. SELECT FEATURES FOR ML
# ============================================================================
print("\n[6] Selecting Features for Machine Learning")
print("-" * 80)

# Define feature sets
numerical_features = [
    'DELAI_POINTAGE_BAD_CAPPED',
    'TERMINAL_RISK_SCORE',
    'IMPORTER_RISK_SCORE',
    'COUNTRY_RISK_SCORE',
    'PORT_RISK_SCORE',
    'MERCHANDISE_RISK_SCORE',
    'IMPORTER_FREQUENCY',
    'MONTH',
    'QUARTER',
    'DAY_OF_WEEK'
]

encoded_features = [
    'ID_TERMINAL_ENCODED',
    'ID_MARCHANDISE_ENCODED',
    'ID_PAYS_CHARGEMENT_ENCODED',
    'ID_PORT_CHARGEMENT_ENCODED',
    'LMD_LMS_ENCODED',
    'BAD_DELAY_CLASS_ENCODED'
]

# Filter features that exist in  dataset
numerical_features = [f for f in numerical_features if f in df_ml.columns]
encoded_features = [f for f in encoded_features if f in df_ml.columns]

all_features = numerical_features + encoded_features

print(f"\nSelected Features ({len(all_features)} total):")
print(f"  Numerical: {len(numerical_features)}")
for f in numerical_features:
    print(f"    - {f}")
print(f"  Encoded: {len(encoded_features)}")
for f in encoded_features:
    print(f"    - {f}")

# ============================================================================
# 7. PREPARE DATASETS
# ============================================================================
print("\n[7] Preparing Train/Test Datasets")
print("-" * 80)

# Remove rows with missing target
df_ml_clean = df_ml[df_ml['DELAI_SEJOUR'].notna()].copy()

# Create feature matrix X and target vectors y
X = df_ml_clean[all_features]
y_regression = df_ml_clean['DELAI_SEJOUR_CAPPED']
y_classification = df_ml_clean['LONG_DELAY']

print(f"Dataset size: {len(X):,} records")
print(f"Features: {X.shape[1]} columns")
print(f"Target (regression): DELAI_SEJOUR_CAPPED")
print(f"Target (classification): LONG_DELAY ({y_classification.sum():,} positives, {(~y_classification.astype(bool)).sum():,} negatives)")

# Train/Test Split
X_train, X_test, y_train_reg, y_test_reg = train_test_split(
    X, y_regression, test_size=0.2, random_state=42
)

_, _, y_train_class, y_test_class = train_test_split(
    X, y_classification, test_size=0.2, random_state=42
)

print(f"\nTrain set: {len(X_train):,} records ({len(X_train)/len(X)*100:.1f}%)")
print(f"Test set: {len(X_test):,} records ({len(X_test)/len(X)*100:.1f}%)")

# ============================================================================
# 8. FEATURE SCALING
# ============================================================================
print("\n[8] Feature Scaling")
print("-" * 80)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("✓ Applied StandardScaler to numerical features")
print(f"  Mean: {scaler.mean_[:5]}")  # Show first 5 means
print(f"  Std: {scaler.scale_[:5]}")  # Show first 5 std devs

# ============================================================================
# 9. SAVE PROCESSED DATASETS
# ============================================================================
print("\n[9] Saving Processed Datasets")
print("-" * 80)

# Save full processed dataset
df_ml_clean.to_csv(OUTPUT_PROCESSED / 'processed_full.csv', index=False)
print(f"✓ Saved: processed_full.csv")

# Save train/test sets
train_df = pd.DataFrame(X_train, columns=all_features)
train_df['DELAI_SEJOUR'] = y_train_reg.values
train_df['LONG_DELAY'] = y_train_class.values
train_df.to_csv(OUTPUT_PROCESSED / 'train_set.csv', index=False)
print(f"✓ Saved: train_set.csv")

test_df = pd.DataFrame(X_test, columns=all_features)
test_df['DELAI_SEJOUR'] = y_test_reg.values
test_df['LONG_DELAY'] = y_test_class.values
test_df.to_csv(OUTPUT_PROCESSED / 'test_set.csv', index=False)
print(f"✓ Saved: test_set.csv")

# Save scaled versions
np.save(OUTPUT_PROCESSED / 'X_train_scaled.npy', X_train_scaled)
np.save(OUTPUT_PROCESSED / 'X_test_scaled.npy', X_test_scaled)
print(f"✓ Saved: X_train_scaled.npy, X_test_scaled.npy")

# ============================================================================
# 10. FEATURE IMPORTANCE PREVIEW (Correlation-based)
# ============================================================================
print("\n[10] Feature Importance Preview")
print("-" * 80)

# Correlation with target
feature_correlations = X_train.corrwith(y_train_reg).abs().sort_values(ascending=False)
print("\nTop 10 Features by Correlation with Dwell Time:")
print(feature_correlations.head(10))

# Visualization
plt.figure(figsize=(10, 8))
feature_correlations.head(15).plot(kind='barh', color='steelblue', edgecolor='black')
plt.xlabel('Absolute Correlation with Dwell Time', fontweight='bold')
plt.ylabel('Feature', fontweight='bold')
plt.title('Top 15 Features by Correlation with Dwell Time', fontsize=14, fontweight='bold')
plt.grid(axis='x', alpha=0.3)
plt.tight_layout()
plt.savefig(OUTPUT_FIGURES / 'feature_importance_correlation.png', dpi=300, bbox_inches='tight')
print("✓ Feature importance plot saved")
plt.close()

# ============================================================================
# 11. GENERATE ML PREPARATION REPORT
# ============================================================================
print("\n[11] Generating ML preparation report...")

report = []
report.append("="*80)
report.append("ML PREPARATION REPORT - PortNet Container Dwell Time")
report.append("="*80)
report.append(f"\nGenerated: {pd.Timestamp.now()}")

report.append(f"\n1. FEATURE ENGINEERING")
report.append(f"   Created {len(all_features)} features for ML modeling")
report.append(f"   - {len(numerical_features)} numerical features")
report.append(f"   - {len(encoded_features)} encoded categorical features")

report.append(f"\n2. DATASET SPLIT")
report.append(f"   Total records: {len(X):,}")
report.append(f"   Training set: {len(X_train):,} (80%)")
report.append(f"   Test set: {len(X_test):,} (20%)")

report.append(f"\n3. MODELING TASKS")
report.append(f"   Task 1: Regression - Predict exact dwell time (DELAI_SEJOUR)")
report.append(f"   Task 2: Classification - Predict long delays >10 days (LONG_DELAY)")

report.append(f"\n4. TOP PREDICTIVE FEATURES")
for i, (feature, corr) in enumerate(feature_correlations.head(5).items(), 1):
    report.append(f"   {i}. {feature}: {corr:.3f}")

report.append(f"\n5. NEXT STEPS")
report.append(f"   • Train regression models (Linear Regression, Random Forest, XGBoost)")
report.append(f"   • Train classification models (Logistic Regression, Random Forest, XGBoost)")
report.append(f"   • Perform hyperparameter tuning")
report.append(f"   • Evaluate model performance (RMSE, MAE, Accuracy, F1-score)")
report.append(f"   • Generate feature importance from tree-based models")

report_text = "\n".join(report)
print(report_text)

with open(OUTPUT_REPORTS / 'ml_preparation_summary.txt', 'w', encoding='utf-8') as f:
    f.write(report_text)
print(f"\n✓ ML preparation summary saved")

print("\n" + "="*80)
print("ML PREPARATION COMPLETE")
print("="*80)
print("\nProcessed datasets saved to:", OUTPUT_PROCESSED)
