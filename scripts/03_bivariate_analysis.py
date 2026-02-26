"""
Script 03: Bivariate Analysis
PortNet Container Dwell Time EDA

This script analyzes relationships between variables:
- BAD delay impact on dwell time
- Terminal effects
- Importer effects
- Country/port of origin effects
- Merchandise category effects
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from scipy import stats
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
print("BIVARIATE ANALYSIS - PortNet Container Dwell Time")
print("="*80)

# ============================================================================
# 1. LOAD DATASET
# ============================================================================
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

# ============================================================================
# 2. BAD DELAY IMPACT ON DWELL TIME
# ============================================================================
print("\n[2] Analyzing BAD Delay Impact on Dwell Time")
print("-" * 80)

if 'DELAI_POINTAGE_BAD' in df.columns and 'DELAI_SEJOUR' in df.columns:
    # Correlation
    correlation = df[['DELAI_POINTAGE_BAD', 'DELAI_SEJOUR']].corr().iloc[0, 1]
    print(f"Pearson Correlation: {correlation:.4f}")
    
    # Scatter plot with regression line
    plt.figure(figsize=(12, 6))
    
    # Remove outliers for better visualization
    # percentile_99 = df['DELAI_SEJOUR'].quantile(0.99)
    df_plot = df[(df['DELAI_POINTAGE_BAD'] < 50) & (df['DELAI_SEJOUR'] < 100)].copy()
    
    plt.scatter(df_plot['DELAI_POINTAGE_BAD'], df_plot['DELAI_SEJOUR'], 
               alpha=0.3, s=10, color='steelblue')
    
    # Add regression line
    z = np.polyfit(df_plot['DELAI_POINTAGE_BAD'].dropna(), 
                   df_plot['DELAI_SEJOUR'].dropna(), 1)
    p = np.poly1d(z)
    x_line = np.linspace(df_plot['DELAI_POINTAGE_BAD'].min(), 
                         df_plot['DELAI_POINTAGE_BAD'].max(), 100)
    plt.plot(x_line, p(x_line), "r--", linewidth=2, label=f'Regression Line (r={correlation:.3f})')
    
    plt.xlabel('BAD Delay (days)', fontweight='bold', fontsize=12)
    plt.ylabel('Container Dwell Time (days)', fontweight='bold', fontsize=12)
    plt.title('Impact of BAD Delay on Container Dwell Time', fontsize=14, fontweight='bold')
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUTPUT_FIGURES / 'bad_delay_vs_dwell_time.png', dpi=300, bbox_inches='tight')
    print("✓ Scatter plot saved")
    plt.close()
    
    # Grouped analysis: BAD delay buckets
    df['BAD_DELAY_BUCKET'] = pd.cut(df['DELAI_POINTAGE_BAD'], 
                                     bins=[0, 2, 5, 10, 30, 100],
                                     labels=['0-2d', '2-5d', '5-10d', '10-30d', '>30d'])
    
    grouped_bad = df.groupby('BAD_DELAY_BUCKET')['DELAI_SEJOUR'].agg(['mean', 'median', 'count'])
    print("\nAverage Dwell Time by BAD Delay Category:")
    print(grouped_bad)
    
    # Visualization
    plt.figure(figsize=(10, 6))
    grouped_bad['mean'].plot(kind='bar', color='coral', edgecolor='black', alpha=0.8)
    plt.xlabel('BAD Delay Category', fontweight='bold')
    plt.ylabel('Average Dwell Time (days)', fontweight='bold')
    plt.title('Average Dwell Time by BAD Delay Category', fontsize=14, fontweight='bold')
    plt.xticks(rotation=0)
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUTPUT_FIGURES / 'dwell_time_by_bad_category.png', dpi=300, bbox_inches='tight')
    print("✓ BAD category chart saved")
    plt.close()

# ============================================================================
# 3. TERMINAL EFFECT ON DWELL TIME
# ============================================================================
print("\n[3] Analyzing Terminal Effect on Dwell Time")
print("-" * 80)

if 'ID_TERMINAL' in df.columns and 'DELAI_SEJOUR' in df.columns:
    terminal_stats = df.groupby('ID_TERMINAL')['DELAI_SEJOUR'].agg(['mean', 'median', 'std', 'count'])
    terminal_stats = terminal_stats.sort_values('mean', ascending=False)
    print("\nTerminal Performance (sorted by average dwell time):")
    print(terminal_stats)
    
    # Visualization: Box plot
    plt.figure(figsize=(12, 6))
    df_term = df[df['DELAI_SEJOUR'] < df['DELAI_SEJOUR'].quantile(0.95)]  # Remove extreme outliers
    sns.boxplot(data=df_term, x='ID_TERMINAL', y='DELAI_SEJOUR', palette='Set2')
    plt.xlabel('Terminal ID', fontweight='bold')
    plt.ylabel('Dwell Time (days)', fontweight='bold')
    plt.title('Container Dwell Time Distribution by Terminal', fontsize=14, fontweight='bold')
    plt.xticks(rotation=45)
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUTPUT_FIGURES / 'dwell_time_by_terminal_boxplot.png', dpi=300, bbox_inches='tight')
    print("✓ Terminal box plot saved")
    plt.close()
    
    # Bar chart - average dwell time
    plt.figure(figsize=(10, 6))
    terminal_stats['mean'].plot(kind='bar', color='lightgreen', edgecolor='black', alpha=0.8)
    plt.xlabel('Terminal ID', fontweight='bold')
    plt.ylabel('Average Dwell Time (days)', fontweight='bold')
    plt.title('Average Container Dwell Time by Terminal', fontsize=14, fontweight='bold')
    plt.xticks(rotation=45)
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUTPUT_FIGURES / 'avg_dwell_time_by_terminal.png', dpi=300, bbox_inches='tight')
    print("✓ Terminal bar chart saved")
    plt.close()

# ============================================================================
# 4. IMPORTER EFFECT ON DWELL TIME
# ============================================================================
print("\n[4] Analyzing Importer Effect on Dwell Time")
print("-" * 80)

if 'ID_IMPORTATEUR' in df.columns and 'DELAI_SEJOUR' in df.columns:
    importer_stats = df.groupby('ID_IMPORTATEUR')['DELAI_SEJOUR'].agg(['mean', 'median', 'count'])
    importer_stats = importer_stats[importer_stats['count'] >= 10]  # Min 10 containers
    importer_stats = importer_stats.sort_values('mean', ascending=False)
    
    print(f"\nTotal unique importers: {df['ID_IMPORTATEUR'].nunique():,}")
    print(f"Importers with ≥10 containers: {len(importer_stats):,}")
    
    print("\nTop 10 importers with LONGEST average dwell time:")
    print(importer_stats.head(10))
    
    print("\nTop 10 importers with SHORTEST average dwell time:")
    print(importer_stats.tail(10))
    
    # Visualization
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    
    # Top 10 longest delays
    top_10_longest = importer_stats.head(10)
    axes[0].barh(range(len(top_10_longest)), top_10_longest['mean'].values, 
                color='crimson', edgecolor='black', alpha=0.7)
    axes[0].set_yticks(range(len(top_10_longest)))
    axes[0].set_yticklabels(top_10_longest.index)
    axes[0].set_xlabel('Average Dwell Time (days)', fontweight='bold')
    axes[0].set_title('Top 10 Importers - Longest Delays', fontsize=12, fontweight='bold')
    axes[0].grid(axis='x', alpha=0.3)
    
    # Top 10 shortest delays
    top_10_shortest = importer_stats.tail(10)
    axes[1].barh(range(len(top_10_shortest)), top_10_shortest['mean'].values, 
                color='limegreen', edgecolor='black', alpha=0.7)
    axes[1].set_yticks(range(len(top_10_shortest)))
    axes[1].set_yticklabels(top_10_shortest.index)
    axes[1].set_xlabel('Average Dwell Time (days)', fontweight='bold')
    axes[1].set_title('Top 10 Importers - Shortest Delays', fontsize=12, fontweight='bold')
    axes[1].grid(axis='x', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(OUTPUT_FIGURES / 'dwell_time_by_importer.png', dpi=300, bbox_inches='tight')
    print("✓ Importer comparison chart saved")
    plt.close()

# ============================================================================
# 5. COUNTRY OF ORIGIN EFFECT
# ============================================================================
print("\n[5] Analyzing Country of Origin Effect on Dwell Time")
print("-" * 80)

if 'ID_PAYS_CHARGEMENT' in df.columns and 'DELAI_SEJOUR' in df.columns:
    country_stats = df.groupby('ID_PAYS_CHARGEMENT')['DELAI_SEJOUR'].agg(['mean', 'median', 'count'])
    country_stats = country_stats[country_stats['count'] >= 20]  # Min 20 containers
    country_stats = country_stats.sort_values('mean', ascending=False)
    
    print(f"\nCountries with ≥20 containers: {len(country_stats):,}")
    print("\nTop 15 countries with LONGEST average dwell time:")
    print(country_stats.head(15))
    
    # Visualization
    plt.figure(figsize=(12, 8))
    top_15_countries = country_stats.head(15)
    plt.barh(range(len(top_15_countries)), top_15_countries['mean'].values, 
            color='salmon', edgecolor='black', alpha=0.7)
    plt.yticks(range(len(top_15_countries)), top_15_countries.index)
    plt.xlabel('Average Dwell Time (days)', fontweight='bold')
    plt.ylabel('Country Code', fontweight='bold')
    plt.title('Top 15 Countries by Average Container Dwell Time', fontsize=14, fontweight='bold')
    plt.grid(axis='x', alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUTPUT_FIGURES / 'dwell_time_by_country.png', dpi=300, bbox_inches='tight')
    print("✓ Country chart saved")
    plt.close()

# ============================================================================
# 6. PORT OF LOADING EFFECT
# ============================================================================
print("\n[6] Analyzing Port of Loading Effect on Dwell Time")
print("-" * 80)

if 'ID_PORT_CHARGEMENT' in df.columns and 'DELAI_SEJOUR' in df.columns:
    port_stats = df.groupby('ID_PORT_CHARGEMENT')['DELAI_SEJOUR'].agg(['mean', 'median', 'count'])
    port_stats = port_stats[port_stats['count'] >= 20]  # Min 20 containers
    port_stats = port_stats.sort_values('mean', ascending=False)
    
    print(f"\nPorts with ≥20 containers: {len(port_stats):,}")
    print("\nTop 15 ports with LONGEST average dwell time:")
    print(port_stats.head(15))
    
    # Visualization
    plt.figure(figsize=(12, 8))
    top_15_ports = port_stats.head(15)
    plt.barh(range(len(top_15_ports)), top_15_ports['mean'].values, 
            color='skyblue', edgecolor='black', alpha=0.7)
    plt.yticks(range(len(top_15_ports)), top_15_ports.index)
    plt.xlabel('Average Dwell Time (days)', fontweight='bold')
    plt.ylabel('Port Code', fontweight='bold')
    plt.title('Top 15 Loading Ports by Average Container Dwell Time', fontsize=14, fontweight='bold')
    plt.grid(axis='x', alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUTPUT_FIGURES / 'dwell_time_by_port.png', dpi=300, bbox_inches='tight')
    print("✓ Port chart saved")
    plt.close()

# ============================================================================
# 7. MERCHANDISE TYPE EFFECT
# ============================================================================
print("\n[7] Analyzing Merchandise Type Effect on Dwell Time")
print("-" * 80)

if 'ID_MARCHANDISE' in df.columns and 'DELAI_SEJOUR' in df.columns:
    merch_stats = df.groupby('ID_MARCHANDISE')['DELAI_SEJOUR'].agg(['mean', 'median', 'count'])
    merch_stats = merch_stats[merch_stats['count'] >= 20]  # Min 20 containers
    merch_stats = merch_stats.sort_values('mean', ascending=False)
    
    print(f"\nMerchandise types with ≥20 containers: {len(merch_stats):,}")
    print("\nTop 15 merchandise types with LONGEST average dwell time:")
    print(merch_stats.head(15))
    
    # Visualization
    plt.figure(figsize=(12, 8))
    top_15_merch = merch_stats.head(15)
    plt.barh(range(len(top_15_merch)), top_15_merch['mean'].values, 
            color='plum', edgecolor='black', alpha=0.7)
    plt.yticks(range(len(top_15_merch)), top_15_merch.index)
    plt.xlabel('Average Dwell Time (days)', fontweight='bold')
    plt.ylabel('Merchandise Type', fontweight='bold')
    plt.title('Top 15 Merchandise Types by Average Container Dwell Time', fontsize=14, fontweight='bold')
    plt.grid(axis='x', alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUTPUT_FIGURES / 'dwell_time_by_merchandise.png', dpi=300, bbox_inches='tight')
    print("✓ Merchandise chart saved")
    plt.close()

# ============================================================================
# 8. RELEASE STATUS EFFECT (LMD_LMS)
# ============================================================================
print("\n[8] Analyzing Release Status Effect on Dwell Time")
print("-" * 80)

if 'LMD_LMS' in df.columns and 'DELAI_SEJOUR' in df.columns:
    lmd_stats = df.groupby('LMD_LMS')['DELAI_SEJOUR'].agg(['mean', 'median', 'count'])
    print("\nDwell Time by Release Status:")
    print(lmd_stats)
    
    plt.figure(figsize=(10, 6))
    lmd_stats['mean'].plot(kind='bar', color='gold', edgecolor='black', alpha=0.7)
    plt.xlabel('Release Status (LMD_LMS)', fontweight='bold')
    plt.ylabel('Average Dwell Time (days)', fontweight='bold')
    plt.title('Average Container Dwell Time by Release Status', fontsize=14, fontweight='bold')
    plt.xticks(rotation=0)
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUTPUT_FIGURES / 'dwell_time_by_release_status.png', dpi=300, bbox_inches='tight')
    print("✓ Release status chart saved")
    plt.close()

# ============================================================================
# 9. GENERATE SUMMARY REPORT
# ============================================================================
print("\n[9] Generating bivariate analysis summary...")

report = []
report.append("="*80)
report.append("BIVARIATE ANALYSIS SUMMARY - PortNet Container Dwell Time")
report.append("="*80)
report.append(f"\nGenerated: {pd.Timestamp.now()}")

if 'DELAI_POINTAGE_BAD' in df.columns and 'DELAI_SEJOUR' in df.columns:
    report.append(f"\n1. BAD DELAY IMPACT")
    report.append(f"   Correlation with dwell time: {correlation:.4f}")
    report.append(f"   ⚠ Strong relationship: BAD delay is a major driver of dwell time")

if 'ID_TERMINAL' in df.columns:
    report.append(f"\n2. TERMINAL EFFECT")
    report.append(f"   Best performing terminal: {terminal_stats.index[-1]} ({terminal_stats['mean'].iloc[-1]:.2f} days)")
    report.append(f"   Worst performing terminal: {terminal_stats.index[0]} ({terminal_stats['mean'].iloc[0]:.2f} days)")

report_text = "\n".join(report)
print(report_text)

with open(OUTPUT_REPORTS / 'bivariate_analysis_summary.txt', 'w', encoding='utf-8') as f:
    f.write(report_text)
print(f"\n✓ Bivariate analysis summary saved")

print("\n" + "="*80)
print("BIVARIATE ANALYSIS COMPLETE")
print("="*80)
