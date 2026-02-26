"""
Script 06: Geographic Analysis
PortNet Container Dwell Time EDA

This script analyzes geographic patterns:
- Country of origin analysis
- Port of loading analysis
- Geographic clustering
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
print("GEOGRAPHIC ANALYSIS - PortNet Container Dwell Time")
print("="*80)

# Load dataset
print("\n[1] Loading dataset...")
try:
    df = pd.read_csv(DATA_PATH, encoding='utf-8')
except:
    df = pd.read_csv(DATA_PATH, encoding='latin-1')

print(f"✓ Dataset loaded: {df.shape[0]:,} rows")

# ============================================================================
# 2. COUNTRY OF ORIGIN COMPREHENSIVE ANALYSIS
# ============================================================================
print("\n[2] Country of Origin Analysis")
print("-" * 80)

if 'ID_PAYS_CHARGEMENT' in df.columns and 'DELAI_SEJOUR' in df.columns:
    country_stats = df.groupby('ID_PAYS_CHARGEMENT').agg({
        'DELAI_SEJOUR': ['mean', 'median', 'std', 'count'],
        'ID_LOT': 'nunique'  # Unique shipments
    })
    country_stats.columns = ['_'.join(col).strip() for col in country_stats.columns.values]
    country_stats = country_stats.rename(columns={
        'DELAI_SEJOUR_mean': 'avg_dwell',
        'DELAI_SEJOUR_median': 'median_dwell',
        'DELAI_SEJOUR_std': 'std_dwell',
        'DELAI_SEJOUR_count': 'containers',
        'ID_LOT_nunique': 'shipments'
    })
    
    # Filter countries with significant volume
    country_stats = country_stats[country_stats['containers'] >= 20]
    country_stats = country_stats.sort_values('avg_dwell', ascending=False)
    
    print(f"\nTotal countries with ≥20 containers: {len(country_stats)}")
    print("\nTop 20 countries by average dwell time:")
    print(country_stats.head(20))
    
    # Categorize countries by risk
    country_stats['risk_category'] = pd.cut(
        country_stats['avg_dwell'],
        bins=[0, df['DELAI_SEJOUR'].quantile(0.33), 
              df['DELAI_SEJOUR'].quantile(0.67), 
              df['DELAI_SEJOUR'].max()],
        labels=['Low Risk', 'Medium Risk', 'High Risk']
    )
    
    print("\nCountries by Risk Category:")
    print(country_stats['risk_category'].value_counts())
    
    # Visualization
    fig, axes = plt.plt.subplots(2, 1, figsize=(14, 12))
    
    # Top 20 countries by delay
    top_20 = country_stats.head(20)
    axes[0].barh(range(len(top_20)), top_20['avg_dwell'], 
                color='indianred', edgecolor='black', alpha=0.7)
    axes[0].set_yticks(range(len(top_20)))
    axes[0].set_yticklabels(top_20.index)
    axes[0].set_xlabel('Average Dwell Time (days)', fontweight='bold')
    axes[0].set_ylabel('Country Code', fontweight='bold')
    axes[0].set_title('Top 20 Countries by Average Container Dwell Time', fontsize=14, fontweight='bold')
    axes[0].grid(axis='x', alpha=0.3)
    
    # Volume vs delay scatter
    axes[1].scatter(country_stats['containers'], country_stats['avg_dwell'], 
                   s=country_stats['containers']*2, alpha=0.5, c=country_stats['avg_dwell'],
                   cmap='YlOrRd', edgecolors='black', linewidth=0.5)
    axes[1].set_xlabel('Number of Containers', fontweight='bold')
    axes[1].set_ylabel('Average Dwell Time (days)', fontweight='bold')
    axes[1].set_title('Country Volume vs. Average Dwell Time', fontsize=14, fontweight='bold')
    axes[1].grid(alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(OUTPUT_FIGURES / 'geographic_country_analysis.png', dpi=300, bbox_inches='tight')
    print("✓ Country analysis plot saved")
    plt.close()

# ============================================================================
# 3. PORT OF LOADING COMPREHENSIVE ANALYSIS
# ============================================================================
print("\n[3] Port of Loading Analysis")
print("-" * 80)

if 'ID_PORT_CHARGEMENT' in df.columns and 'DELAI_SEJOUR' in df.columns:
    port_stats = df.groupby('ID_PORT_CHARGEMENT').agg({
        'DELAI_SEJOUR': ['mean', 'median', 'std', 'count'],
        'ID_LOT': 'nunique'
    })
    port_stats.columns = ['_'.join(col).strip() for col in port_stats.columns.values]
    port_stats = port_stats.rename(columns={
        'DELAI_SEJOUR_mean': 'avg_dwell',
        'DELAI_SEJOUR_median': 'median_dwell',
        'DELAI_SEJOUR_std': 'std_dwell',
        'DELAI_SEJOUR_count': 'containers',
        'ID_LOT_nunique': 'shipments'
    })
    
    port_stats = port_stats[port_stats['containers'] >= 20]
    port_stats = port_stats.sort_values('avg_dwell', ascending=False)
    
    print(f"\nTotal ports with ≥20 containers: {len(port_stats)}")
    print("\nTop 20 ports by average dwell time:")
    print(port_stats.head(20))
    
    # Visualization
    fig, axes = plt.subplots(2, 1, figsize=(14, 12))
    
   # Top 20 ports
    top_20_ports = port_stats.head(20)
    axes[0].barh(range(len(top_20_ports)), top_20_ports['avg_dwell'], 
                color='skyblue', edgecolor='black', alpha=0.7)
    axes[0].set_yticks(range(len(top_20_ports)))
    axes[0].set_yticklabels(top_20_ports.index)
    axes[0].set_xlabel('Average Dwell Time (days)', fontweight='bold')
    axes[0].set_ylabel('Port Code', fontweight='bold')
    axes[0].set_title('Top 20 Loading Ports by Average Container Dwell Time', fontsize=14, fontweight='bold')
    axes[0].grid(axis='x', alpha=0.3)
    
    # Volume vs delay
    axes[1].scatter(port_stats['containers'], port_stats['avg_dwell'], 
                   s=port_stats['containers']*2, alpha=0.5, c=port_stats['avg_dwell'],
                   cmap='Blues', edgecolors='black', linewidth=0.5)
    axes[1].set_xlabel('Number of Containers', fontweight='bold')
    axes[1].set_ylabel('Average Dwell Time (days)', fontweight='bold')
    axes[1].set_title('Port Volume vs. Average Dwell Time', fontsize=14, fontweight='bold')
    axes[1].grid(alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(OUTPUT_FIGURES / 'geographic_port_analysis.png', dpi=300, bbox_inches='tight')
    print("✓ Port analysis plot saved")
    plt.close()

# ============================================================================
# 4. COUNTRY-PORT COMBINATION ANALYSIS
# ============================================================================
print("\n[4] Country-Port Combination Analysis")
print("-" * 80)

if 'ID_PAYS_CHARGEMENT' in df.columns and 'ID_PORT_CHARGEMENT' in df.columns and 'DELAI_SEJOUR' in df.columns:
    combo_stats = df.groupby(['ID_PAYS_CHARGEMENT', 'ID_PORT_CHARGEMENT'])['DELAI_SEJOUR'].agg(['mean', 'count'])
    combo_stats = combo_stats[combo_stats['count'] >= 10]
    combo_stats = combo_stats.sort_values('mean', ascending=False)
    
    print(f"\nTop 15 Country-Port combinations by dwell time:")
    print(combo_stats.head(15))

# ============================================================================
# 5. GEOGRAPHIC RISK MATRIX
# ============================================================================
print("\n[5] Creating Geographic Risk Matrix")
print("-" * 80)

if 'ID_PAYS_CHARGEMENT' in df.columns and 'DELAI_SEJOUR' in df.columns:
    # Create risk categories
    country_risk = df.groupby('ID_PAYS_CHARGEMENT')['DELAI_SEJOUR'].mean()
    
    # Define risk levels based on quartiles
    q1 = country_risk.quantile(0.25)
    q3 = country_risk.quantile(0.75)
    
    low_risk = country_risk[country_risk <= q1]
    medium_risk = country_risk[(country_risk > q1) & (country_risk <= q3)]
    high_risk = country_risk[country_risk > q3]
    
    print(f"\nGeographic Risk Distribution:")
    print(f"  Low Risk Countries: {len(low_risk)} (avg delay: {low_risk.mean():.2f} days)")
    print(f"  Medium Risk Countries: {len(medium_risk)} (avg delay: {medium_risk.mean():.2f} days)")
    print(f"  High Risk Countries: {len(high_risk)} (avg delay: {high_risk.mean():.2f} days)")

# ============================================================================
# 6. GENERATE SUMMARY REPORT
# ============================================================================
print("\n[6] Generating geographic analysis summary...")

report = []
report.append("="*80)
report.append("GEOGRAPHIC ANALYSIS SUMMARY - PortNet Container Dwell Time")
report.append("="*80)
report.append(f"\nGenerated: {pd.Timestamp.now()}")

if 'ID_PAYS_CHARGEMENT' in df.columns:
    report.append(f"\n1. COUNTRY OF ORIGIN")
    report.append(f"   Total countries analyzed: {len(country_stats)}")
    report.append(f"   Highest risk country: {country_stats.index[0]} ({country_stats.iloc[0]['avg_dwell']:.2f} days)")
    report.append(f"   Lowest risk country: {country_stats.index[-1]} ({country_stats.iloc[-1]['avg_dwell']:.2f} days)")

if 'ID_PORT_CHARGEMENT' in df.columns:
    report.append(f"\n2. PORT OF LOADING")
    report.append(f"   Total ports analyzed: {len(port_stats)}")
    report.append(f"   Highest delay port: {port_stats.index[0]} ({port_stats.iloc[0]['avg_dwell']:.2f} days)")

report.append(f"\n3. RECOMMENDATIONS")
report.append(f"   • Implement risk-based customs profiling for high-risk countries")
report.append(f"   • Prioritize pre-clearance for low-risk origins")
report.append(f"   • Investigate high-delay ports for systemic issues")

report_text = "\n".join(report)
print(report_text)

with open(OUTPUT_REPORTS / 'geographic_analysis_summary.txt', 'w', encoding='utf-8') as f:
    f.write(report_text)
print(f"\n✓ Geographic analysis summary saved")

print("\n" + "="*80)
print("GEOGRAPHIC ANALYSIS COMPLETE")
print("="*80)
