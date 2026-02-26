"""
Script 05: Temporal Analysis
PortNet Container Dwell Time EDA

This script analyzes temporal patterns:
- Trends over years
- Seasonal patterns
- Temporal anomalies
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

print("="*80)
print("TEMPORAL ANALYSIS - PortNet Container Dwell Time")
print("="*80)

# Load dataset
print("\n[1] Loading dataset...")
try:
    df = pd.read_csv(DATA_PATH, encoding='utf-8')
except:
    df = pd.read_csv(DATA_PATH, encoding='latin-1')

date_cols = [col for col in df.columns if 'DATE' in col.upper()]
for col in date_cols:
    df[col] = pd.to_datetime(df[col], errors='coerce')

print(f"✓ Dataset loaded: {df.shape[0]:,} rows")

# ============================================================================
# 2. YEAR-OVER-YEAR TREND
# ============================================================================
print("\n[2] Year-over-Year Trend Analysis")
print("-" * 80)

if 'ANNEE' in df.columns and 'DELAI_SEJOUR' in df.columns:
    year_stats = df.groupby('ANNEE')['DELAI_SEJOUR'].agg(['mean', 'median', 'std', 'count'])
    print("\nDwell Time Statistics by Year:")
    print(year_stats)
    
    # Trend visualization
    fig, axes = plt.subplots(2, 1, figsize=(12, 10))
    
    # Average dwell time trend
    axes[0].plot(year_stats.index, year_stats['mean'], marker='o', linewidth=2, 
                color='steelblue', markersize=8, label='Mean')
    axes[0].plot(year_stats.index, year_stats['median'], marker='s', linewidth=2, 
                color='coral', markersize=8, label='Median')
    axes[0].set_xlabel('Year', fontweight='bold')
    axes[0].set_ylabel('Dwell Time (days)', fontweight='bold')
    axes[0].set_title('Container Dwell Time Trend Over Years', fontsize=14, fontweight='bold')
    axes[0].legend()
    axes[0].grid(alpha=0.3)
    
    # Container volume trend
    axes[1].bar(year_stats.index, year_stats['count'], color='lightgreen', 
               edgecolor='black', alpha=0.7)
    axes[1].set_xlabel('Year', fontweight='bold')
    axes[1].set_ylabel('Number of Containers', fontweight='bold')
    axes[1].set_title('Container Volume by Year', fontsize=14, fontweight='bold')
    axes[1].grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(OUTPUT_FIGURES / 'temporal_year_trend.png', dpi=300, bbox_inches='tight')
    print("✓ Year-over-year trend plot saved")
    plt.close()
    
    # Year-over-year change
    year_stats['pct_change'] = year_stats['mean'].pct_change() * 100
    print("\nYear-over-Year Change in Average Dwell Time (%):")
    print(year_stats[['mean', 'pct_change']])

# ============================================================================
# 3. MONTHLY/SEASONAL PATTERNS
# ============================================================================
print("\n[3] Monthly/Seasonal Pattern Analysis")
print("-" * 80)

if 'DATE_POINTAGE' in df.columns and 'DELAI_SEJOUR' in df.columns:
    # Extract month from DATE_POINTAGE
    df['MOIS'] = df['DATE_POINTAGE'].dt.month
    df['MOIS_NOM'] = df['DATE_POINTAGE'].dt.month_name()
    
    # Monthly statistics
    month_stats = df.groupby('MOIS')['DELAI_SEJOUR'].agg(['mean', 'median', 'count'])
    month_stats['month_name'] = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                                  'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][:len(month_stats)]
    
    print("\nDwell Time Statistics by Month:")
    print(month_stats)
    
    # Seasonal visualization
    fig, axes = plt.subplots(2, 1, figsize=(12, 8))
    
    # Monthly average
    axes[0].plot(month_stats.index, month_stats['mean'], marker='o', linewidth=2, 
                color='purple', markersize=8)
    axes[0].set_xticks(month_stats.index)
    axes[0].set_xticklabels(month_stats['month_name'])
    axes[0].set_xlabel('Month', fontweight='bold')
    axes[0].set_ylabel('Average Dwell Time (days)', fontweight='bold')
    axes[0].set_title('Average Container Dwell Time by Month', fontsize=14, fontweight='bold')
    axes[0].grid(alpha=0.3)
    
    # Monthly volume
    axes[1].bar(month_stats.index, month_stats['count'], color='lightcoral', 
               edgecolor='black', alpha=0.7)
    axes[1].set_xticks(month_stats.index)
    axes[1].set_xticklabels(month_stats['month_name'])
    axes[1].set_xlabel('Month', fontweight='bold')
    axes[1].set_ylabel('Number of Containers', fontweight='bold')
    axes[1].set_title('Container Volume by Month', fontsize=14, fontweight='bold')
    axes[1].grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(OUTPUT_FIGURES / 'temporal_monthly_pattern.png', dpi=300, bbox_inches='tight')
    print("✓ Monthly pattern plot saved")
    plt.close()

# ============================================================================
# 4. DAY OF WEEK PATTERN (if applicable)
# ============================================================================
print("\n[4] Day of Week Pattern Analysis")
print("-" * 80)

if 'DATE_POINTAGE' in df.columns and 'DELAI_SEJOUR' in df.columns:
    df['JOUR_SEMAINE'] = df['DATE_POINTAGE'].dt.dayofweek
    df['JOUR_NOM'] = df['DATE_POINTAGE'].dt.day_name()
    
    dow_stats = df.groupby('JOUR_SEMAINE')['DELAI_SEJOUR'].agg(['mean', 'median', 'count'])
    dow_stats['day_name'] = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'][:len(dow_stats)]
    
    print("\nDwell Time Statistics by Day of Week:")
    print(dow_stats)
    
    plt.figure(figsize=(10, 6))
    plt.bar(dow_stats.index, dow_stats['mean'], color='teal', edgecolor='black', alpha=0.7)
    plt.xticks(dow_stats.index, dow_stats['day_name'], rotation=45, ha='right')
    plt.xlabel('Day of Week', fontweight='bold')
    plt.ylabel('Average Dwell Time (days)', fontweight='bold')
    plt.title('Average Container Dwell Time by Day of Week', fontsize=14, fontweight='bold')
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUTPUT_FIGURES / 'temporal_day_of_week.png', dpi=300, bbox_inches='tight')
    print("✓ Day of week pattern plot saved")
    plt.close()

# ============================================================================
# 5. TEMPORAL ANOMALIES
# ============================================================================
print("\n[5] Detecting Temporal Anomalies")
print("-" * 80)

if 'ANNEE' in df.columns and 'DELAI_SEJOUR' in df.columns:
    # Group by year-month if possible
    if 'MOIS' in df.columns:
        df['ANNEE_MOIS'] = df['ANNEE'].astype(str) + '-' + df['MOIS'].astype(str).str.zfill(2)
        monthly_avg = df.groupby('ANNEE_MOIS')['DELAI_SEJOUR'].mean()
        
        # Detect outlier months (>2 std dev from mean)
        mean_delay = monthly_avg.mean()
        std_delay = monthly_avg.std()
        
        anomalies = monthly_avg[(monthly_avg > mean_delay + 2*std_delay) | 
                               (monthly_avg < mean_delay - 2*std_delay)]
        
        if len(anomalies) > 0:
            print(f"\nAnomalous months detected (>2σ from mean):")
            print(anomalies)
        else:
            print("\nNo significant temporal anomalies detected")

# ============================================================================
# 6. QUARTER ANALYSIS
# ============================================================================
print("\n[6] Quarterly Analysis")
print("-" * 80)

if 'DATE_POINTAGE' in df.columns and 'DELAI_SEJOUR' in df.columns:
    df['TRIMESTRE'] = df['DATE_POINTAGE'].dt.quarter
    
    quarter_stats = df.groupby('TRIMESTRE')['DELAI_SEJOUR'].agg(['mean', 'median', 'count'])
    print("\nDwell Time Statistics by Quarter:")
    print(quarter_stats)
    
    plt.figure(figsize=(10, 6))
    plt.bar(quarter_stats.index, quarter_stats['mean'], color='gold', edgecolor='black', alpha=0.7)
    plt.xticks(quarter_stats.index, [f'Q{i}' for i in quarter_stats.index])
    plt.xlabel('Quarter', fontweight='bold')
    plt.ylabel('Average Dwell Time (days)', fontweight='bold')
    plt.title('Average Container Dwell Time by Quarter', fontsize=14, fontweight='bold')
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUTPUT_FIGURES / 'temporal_quarterly_pattern.png', dpi=300, bbox_inches='tight')
    print("✓ Quarterly pattern plot saved")
    plt.close()

# ============================================================================
# 7. GENERATE SUMMARY REPORT
# ============================================================================
print("\n[7] Generating temporal analysis summary...")

report = []
report.append("="*80)
report.append("TEMPORAL ANALYSIS SUMMARY - PortNet Container Dwell Time")
report.append("="*80)
report.append(f"\nGenerated: {pd.Timestamp.now()}")

if 'ANNEE' in df.columns:
    report.append(f"\n1. YEAR-OVER-YEAR TRENDS")
    report.append(f"   Years covered: {year_stats.index.min()} to {year_stats.index.max()}")
    report.append(f"   Overall trend: {'Improving' if year_stats['mean'].iloc[-1] < year_stats['mean'].iloc[0] else 'Deteriorating'}")

if 'MOIS' in df.columns:
    report.append(f"\n2. SEASONAL PATTERNS")
    best_month = month_stats['mean'].idxmin()
    worst_month = month_stats['mean'].idxmax()
    report.append(f"   Best month: {month_stats.loc[best_month, 'month_name']} ({month_stats.loc[best_month, 'mean']:.2f} days)")
    report.append(f"   Worst month: {month_stats.loc[worst_month, 'month_name']} ({month_stats.loc[worst_month, 'mean']:.2f} days)")

report_text = "\n".join(report)
print(report_text)

with open(OUTPUT_REPORTS / 'temporal_analysis_summary.txt', 'w', encoding='utf-8') as f:
    f.write(report_text)
print(f"\n✓ Temporal analysis summary saved")

print("\n" + "="*80)
print("TEMPORAL ANALYSIS COMPLETE")
print("="*80)
