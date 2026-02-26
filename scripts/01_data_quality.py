"""
Script 01: Data Quality Analysis
PortNet Container Dwell Time EDA

This script performs comprehensive data quality checks including:
- Data loading and initial inspection
- Missing value analysis  
- Duplicate detection
- Date validation and consistency checks
- Data quality report generation
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# Set visualization style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("deep")

# Paths
DATA_PATH = Path("../data/data.csv")
OUTPUT_FIGURES = Path("../outputs/figures")
OUTPUT_REPORTS = Path("../outputs/reports")

# Create output directories if they don't exist
OUTPUT_FIGURES.mkdir(parents=True, exist_ok=True)
OUTPUT_REPORTS.mkdir(parents=True, exist_ok=True)

print("="*80)
print("DATA QUALITY ANALYSIS - PortNet Container Dwell Time")
print("="*80)

# ============================================================================
# 1. LOAD DATASET
# ============================================================================
print("\n[1] Loading dataset...")
try:
    df = pd.read_csv(DATA_PATH, encoding='utf-8')
    print(f"✓ Dataset loaded successfully: {df.shape[0]:,} rows × {df.shape[1]} columns")
except Exception as e:
    try:
        df = pd.read_csv(DATA_PATH, encoding='latin-1')
        print(f"✓ Dataset loaded with latin-1 encoding: {df.shape[0]:,} rows × {df.shape[1]} columns")
    except Exception as e:
        print(f"✗ Error loading dataset: {e}")
        exit(1)

# ============================================================================
# 2. DATASET OVERVIEW
# ============================================================================
print("\n[2] Dataset Overview")
print("-" * 80)
print(f"Number of records: {df.shape[0]:,}")
print(f"Number of features: {df.shape[1]}")
print(f"\nColumn names:")
for i, col in enumerate(df.columns, 1):
    print(f"  {i:2d}. {col}")

print("\n[3] First 5 rows:")
print(df.head())

print("\n[4] Data Types:")
print(df.dtypes)

print("\n[5] Basic Statistics:")
print(df.describe())

# ============================================================================
# 3. MISSING VALUE ANALYSIS
# ============================================================================
print("\n[6] Missing Value Analysis")
print("-" * 80)

missing_df = pd.DataFrame({
    'Column': df.columns,
    'Missing_Count': df.isnull().sum(),
    'Missing_Percentage': (df.isnull().sum() / len(df) * 100).round(2)
})
missing_df = missing_df[missing_df['Missing_Count'] > 0].sort_values('Missing_Count', ascending=False)

if len(missing_df) > 0:
    print("\nColumns with missing values:")
    print(missing_df.to_string(index=False))
    
    # Visualize missing values
    plt.figure(figsize=(12, 6))
    sns.heatmap(df.isnull(), cbar=True, yticklabels=False, cmap='viridis')
    plt.title('Missing Value Heatmap', fontsize=14, fontweight='bold')
    plt.xlabel('Columns')
    plt.tight_layout()
    plt.savefig(OUTPUT_FIGURES / 'missing_values_heatmap.png', dpi=300, bbox_inches='tight')
    print(f"✓ Missing value heatmap saved")
    plt.close()
    
    # Missing values bar chart
    if len(missing_df) > 0:
        plt.figure(figsize=(10, 6))
        plt.barh(missing_df['Column'], missing_df['Missing_Percentage'], color='coral')
        plt.xlabel('Missing Percentage (%)', fontweight='bold')
        plt.ylabel('Column', fontweight='bold')
        plt.title('Missing Values by Column', fontsize=14, fontweight='bold')
        plt.tight_layout()
        plt.savefig(OUTPUT_FIGURES / 'missing_values_percentage.png', dpi=300, bbox_inches='tight')
        print(f"✓ Missing value percentage chart saved")
        plt.close()
else:
    print("✓ No missing values found in the dataset!")

# ============================================================================
# 4. DUPLICATE ANALYSIS
# ============================================================================
print("\n[7] Duplicate Records Analysis")
print("-" * 80)

duplicates = df.duplicated().sum()
print(f"Number of duplicate rows: {duplicates:,}")

if duplicates > 0:
    duplicate_percentage = (duplicates / len(df) * 100)
    print(f"Percentage of duplicates: {duplicate_percentage:.2f}%")
    print("\nSample duplicate records:")
    print(df[df.duplicated(keep=False)].head(10))
else:
    print("✓ No duplicate records found!")

# ============================================================================
# 5. DATE VALIDATION
# ============================================================================
print("\n[8] Date Column Validation")
print("-" * 80)

# Identify date columns
date_columns = [col for col in df.columns if 'DATE' in col.upper()]
print(f"Date columns detected: {date_columns}")

for col in date_columns:
    print(f"\n  Analyzing: {col}")
    try:
        # Convert to datetime
        df[col] = pd.to_datetime(df[col], errors='coerce')
        
        # Check for invalid dates (NaT)
        invalid_dates = df[col].isna().sum()
        print(f"    - Invalid dates: {invalid_dates}")
        print(f"    - Date range: {df[col].min()} to {df[col].max()}")
        print(f"    - Data type: {df[col].dtype}")
    except Exception as e:
        print(f"    ✗ Error processing {col}: {e}")

# ============================================================================
# 6. DATE CONSISTENCY CHECKS
# ============================================================================
print("\n[9] Date Consistency Checks")
print("-" * 80)

if 'DATE_POINTAGE' in df.columns and 'DATE_VALIDATION_BAD' in df.columns:
    print("Checking: DATE_VALIDATION_BAD should be >= DATE_POINTAGE")
    
    # Filter out rows where either date is missing
    date_mask = df['DATE_POINTAGE'].notna() & df['DATE_VALIDATION_BAD'].notna()
    date_subset = df[date_mask].copy()
    
    # Check date consistency
    inconsistent = date_subset[date_subset['DATE_VALIDATION_BAD'] < date_subset['DATE_POINTAGE']]
    
    print(f"  Total records with both dates: {len(date_subset):,}")
    print(f"  Records where BAD date < Pointage date: {len(inconsistent):,}")
    
    if len(inconsistent) > 0:
        print(f"  ⚠ Warning: {(len(inconsistent)/len(date_subset)*100):.2f}% of records have date inconsistencies")
        print("\n  Sample inconsistent records:")
        print(inconsistent[['DATE_POINTAGE', 'DATE_VALIDATION_BAD', 'DELAI_POINTAGE_BAD']].head())
    else:
        print("  ✓ All dates are consistent!")

# ============================================================================
# 7. NUMERICAL RANGE VALIDATION
# ============================================================================
print("\n[10] Numerical Range Validation")
print("-" * 80)

# Check for negative delays
if 'DELAI_SEJOUR' in df.columns:
    negative_sejour = (df['DELAI_SEJOUR'] < 0).sum()
    print(f"DELAI_SEJOUR - Negative values: {negative_sejour}")
    if negative_sejour > 0:
        print(f"  ⚠ Warning: {negative_sejour} records have negative dwell time!")
        print(f"  Range: {df['DELAI_SEJOUR'].min()} to {df['DELAI_SEJOUR'].max()}")

if 'DELAI_POINTAGE_BAD' in df.columns:
    negative_bad = (df['DELAI_POINTAGE_BAD'] < 0).sum()
    print(f"DELAI_POINTAGE_BAD - Negative values: {negative_bad}")
    if negative_bad > 0:
        print(f"  ⚠ Warning: {negative_bad} records have negative BAD delay!")
        print(f"  Range: {df['DELAI_POINTAGE_BAD'].min()} to {df['DELAI_POINTAGE_BAD'].max()}")

# ============================================================================
# 8. GENERATE DATA QUALITY REPORT
# ============================================================================
print("\n[11] Generating Data Quality Report...")
print("-" * 80)

report = []
report.append("="*80)
report.append("DATA QUALITY REPORT - PortNet Container Dwell Time Analysis")
report.append("="*80)
report.append(f"\nGenerated: {pd.Timestamp.now()}")
report.append(f"\n1. DATASET OVERVIEW")
report.append(f"   - Total records: {df.shape[0]:,}")
report.append(f"   - Total features: {df.shape[1]}")
report.append(f"   - Memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")

report.append(f"\n2. MISSING VALUES")
if len(missing_df) > 0:
    report.append(f"   - Columns with missing values: {len(missing_df)}")
    for _, row in missing_df.iterrows():
        report.append(f"     • {row['Column']}: {row['Missing_Count']:,} ({row['Missing_Percentage']:.2f}%)")
else:
    report.append("   ✓ No missing values")

report.append(f"\n3. DUPLICATES")
report.append(f"   - Duplicate records: {duplicates:,}")

report.append(f"\n4. DATA TYPES")
for col in df.columns:
    report.append(f"   - {col}: {df[col].dtype}")

report.append(f"\n5. DATE VALIDATION")
for col in date_columns:
    invalid = df[col].isna().sum()
    report.append(f"   - {col}: {invalid} invalid dates")

report.append(f"\n6. RECOMMENDATIONS")
if len(missing_df) > 0:
    report.append("   • Decide on missing value treatment strategy")
if duplicates > 0:
    report.append(f"   • Consider removing {duplicates:,} duplicate records")
if 'DATE_POINTAGE' in df.columns and 'DATE_VALIDATION_BAD' in df.columns:
    if len(inconsistent) > 0:
        report.append(f"   • Investigate {len(inconsistent):,} records with date inconsistencies")

report_text = "\n".join(report)
print(report_text)

# Save report
report_path = OUTPUT_REPORTS / 'data_quality_report.txt'
with open(report_path, 'w', encoding='utf-8') as f:
    f.write(report_text)
print(f"\n✓ Data quality report saved: {report_path}")

# ============================================================================
# 9. SAVE BASIC INFO
# ============================================================================
info_path = OUTPUT_REPORTS / 'dataset_info.txt'
with open(info_path, 'w', encoding='utf-8') as f:
    df.info(buf=f)
print(f"✓ Dataset info saved: {info_path}")

print("\n" + "="*80)
print("DATA QUALITY ANALYSIS COMPLETE")
print("="*80)
print(f"\nOutputs saved to:")
print(f"  - Figures: {OUTPUT_FIGURES}")
print(f"  - Reports: {OUTPUT_REPORTS}")
