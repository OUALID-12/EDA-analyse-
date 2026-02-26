"""
PortNet Container Dwell Time - Complete Visual Dashboard
Comprehensive matplotlib dashboard showing all key analysis metrics
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# Set style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("Set2")

print("="*80)
print("PORTNET CONTAINER DWELL TIME - COMPREHENSIVE DASHBOARD")
print("="*80)

# Load data
DATA_PATH = Path("data/data.csv")
print("\n📊 Loading dataset...")

try:
    # Try semicolon delimiter first (based on your data format)
    df = pd.read_csv(DATA_PATH, sep=';', encoding='utf-8')
    print(f"✓ Loaded with semicolon delimiter")
except:
    try:
        df = pd.read_csv(DATA_PATH, encoding='utf-8')
        print(f"✓ Loaded with default delimiter")
    except:
        df = pd.read_csv(DATA_PATH, encoding='latin-1')
        print(f"✓ Loaded with latin-1 encoding")

# Clean column names (remove leading semicolon if present)
df.columns = df.columns.str.strip().str.lstrip(';')

print(f"📦 Dataset: {df.shape[0]:,} records × {df.shape[1]} columns")
print(f"📅 Columns: {list(df.columns)}")

# Convert dates
for col in ['DATE_POINTAGE', 'DATE_VALIDATION_BAD']:
    if col in df.columns:
        df[col] = pd.to_datetime(df[col], errors='coerce')

print("\n🎨 Creating comprehensive dashboard...")

# Create figure with subplots
fig = plt.figure(figsize=(20, 12))
fig.suptitle('PortNet Container Dwell Time - Complete Analysis Dashboard', 
             fontsize=20, fontweight='bold', y=0.98)

# Define grid
gs = fig.add_gridspec(4, 4, hspace=0.3, wspace=0.3)

# ============================================================================
# PANEL 1: Dataset Overview (Top Left)
# ============================================================================
ax1 = fig.add_subplot(gs[0, 0])
ax1.axis('off')
ax1.text(0.5, 0.9, '📊 Dataset Overview', ha='center', fontsize=14, fontweight='bold')
ax1.text(0.1, 0.7, f'Total Containers: {len(df):,}', fontsize=11)
if 'ID_LOT' in df.columns:
    ax1.text(0.1, 0.6, f'Unique Shipments: {df["ID_LOT"].nunique():,}', fontsize=11)
if 'ID_IMPORTATEUR' in df.columns:
    ax1.text(0.1, 0.5, f'Unique Importers: {df["ID_IMPORTATEUR"].nunique():,}', fontsize=11)
if 'ID_TERMINAL' in df.columns:
    ax1.text(0.1, 0.4, f'Terminals: {df["ID_TERMINAL"].nunique()}', fontsize=11)
if 'ANNEE' in df.columns:
    ax1.text(0.1, 0.3, f'Years: {df["ANNEE"].min()}-{df["ANNEE"].max()}', fontsize=11)

# ============================================================================
# PANEL 2: Key Metrics (Top Center-Left)
# ============================================================================
ax2 = fig.add_subplot(gs[0, 1])
ax2.axis('off')
if 'DELAI_SEJOUR' in df.columns:
    avg_dwell = df['DELAI_SEJOUR'].mean()
    median_dwell = df['DELAI_SEJOUR'].median()
    ax2.text(0.5, 0.9, '⏱️ Dwell Time KPIs', ha='center', fontsize=14, fontweight='bold')
    ax2.text(0.1, 0.7, f'Average: {avg_dwell:.1f} days', fontsize=11, color='red')
    ax2.text(0.1, 0.6, f'Median: {median_dwell:.1f} days', fontsize=11)
    ax2.text(0.1, 0.5, f'Max: {df["DELAI_SEJOUR"].max():.0f} days', fontsize=11)
    pct_delayed = (df['DELAI_SEJOUR'] > 10).mean() * 100
    ax2.text(0.1, 0.4, f'Delayed >10d: {pct_delayed:.1f}%', fontsize=11, color='orange')

# ============================================================================
# PANEL 3: BAD Delay Metrics (Top Center-Right)
# ============================================================================
ax3 = fig.add_subplot(gs[0, 2])
ax3.axis('off')
if 'DELAI_POINTAGE_BAD' in df.columns:
    avg_bad = df['DELAI_POINTAGE_BAD'].mean()
    ax3.text(0.5, 0.9, '📋 BAD Delay KPIs', ha='center', fontsize=14, fontweight='bold')
    ax3.text(0.1, 0.7, f'Average: {avg_bad:.1f} days', fontsize=11, color='darkgreen')
    ax3.text(0.1, 0.6, f'Median: {df["DELAI_POINTAGE_BAD"].median():.1f} days', fontsize=11)
    pct_slow_bad = (df['DELAI_POINTAGE_BAD'] > 5).mean() * 100
    ax3.text(0.1, 0.5, f'Slow BAD >5d: {pct_slow_bad:.1f}%', fontsize=11, color='orange')

# ============================================================================
# PANEL 4: Data Quality (Top Right)
# ============================================================================
ax4 = fig.add_subplot(gs[0, 3])
ax4.axis('off')
missing_count = df.isnull().sum().sum()
dup_count = df.duplicated().sum()
ax4.text(0.5, 0.9, '✓ Data Quality', ha='center', fontsize=14, fontweight='bold')
ax4.text(0.1, 0.7, f'Missing Values: {missing_count:,}', fontsize=11)
ax4.text(0.1, 0.6, f'Duplicates: {dup_count:,}', fontsize=11)
ax4.text(0.1, 0.5, f'Completeness: {100*(1-missing_count/(df.shape[0]*df.shape[1])):.1f}%', 
         fontsize=11, color='green')

# ============================================================================
# PANEL 5: Dwell Time Distribution (Row 2, Left)
# ============================================================================
if 'DELAI_SEJOUR' in df.columns:
    ax5 = fig.add_subplot(gs[1, 0:2])
    df_plot = df[df['DELAI_SEJOUR'] < df['DELAI_SEJOUR'].quantile(0.95)]
    ax5.hist(df_plot['DELAI_SEJOUR'], bins=50, color='steelblue', edgecolor='black', alpha=0.7)
    ax5.axvline(df['DELAI_SEJOUR'].mean(), color='red', linestyle='--', linewidth=2, 
                label=f'Mean: {df["DELAI_SEJOUR"].mean():.1f}d')
    ax5.axvline(df['DELAI_SEJOUR'].median(), color='green', linestyle='--', linewidth=2,
                label=f'Median: {df["DELAI_SEJOUR"].median():.1f}d')
    ax5.set_xlabel('Dwell Time (days)', fontweight='bold')
    ax5.set_ylabel('Frequency', fontweight='bold')
    ax5.set_title('Container Dwell Time Distribution', fontweight='bold')
    ax5.legend()
    ax5.grid(alpha=0.3)

# ============================================================================
# PANEL 6: BAD Delay Distribution (Row 2, Right)
# ============================================================================
if 'DELAI_POINTAGE_BAD' in df.columns:
    ax6 = fig.add_subplot(gs[1, 2:4])
    df_plot = df[df['DELAI_POINTAGE_BAD'] < df['DELAI_POINTAGE_BAD'].quantile(0.95)]
    ax6.hist(df_plot['DELAI_POINTAGE_BAD'], bins=40, color='coral', edgecolor='black', alpha=0.7)
    ax6.axvline(df['DELAI_POINTAGE_BAD'].mean(), color='red', linestyle='--', linewidth=2,
                label=f'Mean: {df["DELAI_POINTAGE_BAD"].mean():.1f}d')
    ax6.set_xlabel('BAD Delay (days)', fontweight='bold')
    ax6.set_ylabel('Frequency', fontweight='bold')
    ax6.set_title('BAD Issuance Delay Distribution', fontweight='bold')
    ax6.legend()
    ax6.grid(alpha=0.3)

# ============================================================================
# PANEL 7: Terminal Performance (Row 3, Left)
# ============================================================================
if 'ID_TERMINAL' in df.columns and 'DELAI_SEJOUR' in df.columns:
    ax7 = fig.add_subplot(gs[2, 0:2])
    terminal_avg = df.groupby('ID_TERMINAL')['DELAI_SEJOUR'].mean().sort_values()
    colors = ['green' if x < df['DELAI_SEJOUR'].mean() else 'red' for x in terminal_avg.values]
    ax7.barh(range(len(terminal_avg)), terminal_avg.values, color=colors, edgecolor='black', alpha=0.7)
    ax7.set_yticks(range(len(terminal_avg)))
    ax7.set_yticklabels(terminal_avg.index)
    ax7.axvline(df['DELAI_SEJOUR'].mean(), color='blue', linestyle='--', linewidth=2, label='Overall Avg')
    ax7.set_xlabel('Average Dwell Time (days)', fontweight='bold')
    ax7.set_ylabel('Terminal', fontweight='bold')
    ax7.set_title('Terminal Performance Comparison', fontweight='bold')
    ax7.legend()
    ax7.grid(axis='x', alpha=0.3)

# ============================================================================
# PANEL 8: Top Countries by Delay (Row 3, Right)
# ============================================================================
if 'ID_PAYS_CHARGEMENT' in df.columns and 'DELAI_SEJOUR' in df.columns:
    ax8 = fig.add_subplot(gs[2, 2:4])
    country_stats = df.groupby('ID_PAYS_CHARGEMENT')['DELAI_SEJOUR'].agg(['mean', 'count'])
    country_stats = country_stats[country_stats['count'] >= 100].sort_values('mean', ascending=False).head(10)
    ax8.barh(range(len(country_stats)), country_stats['mean'].values, color='salmon', 
             edgecolor='black', alpha=0.7)
    ax8.set_yticks(range(len(country_stats)))
    ax8.set_yticklabels(country_stats.index)
    ax8.set_xlabel('Average Dwell Time (days)', fontweight='bold')
    ax8.set_ylabel('Country Code', fontweight='bold')
    ax8.set_title('Top 10 Countries by Average Delay', fontweight='bold')
    ax8.grid(axis='x', alpha=0.3)

# ============================================================================
# PANEL 9: Year Trend (Row 4, Left)
# ============================================================================
if 'ANNEE' in df.columns and 'DELAI_SEJOUR' in df.columns:
    ax9 = fig.add_subplot(gs[3, 0:2])
    year_avg = df.groupby('ANNEE')['DELAI_SEJOUR'].mean()
    ax9.plot(year_avg.index, year_avg.values, marker='o', linewidth=3, 
             markersize=10, color='purple')
    ax9.fill_between(year_avg.index, year_avg.values, alpha=0.3, color='purple')
    ax9.set_xlabel('Year', fontweight='bold')
    ax9.set_ylabel('Average Dwell Time (days)', fontweight='bold')
    ax9.set_title('Dwell Time Trend Over Years', fontweight='bold')
    ax9.grid(alpha=0.3)

# ============================================================================
# PANEL 10: BAD vs Dwell Time Correlation (Row 4, Right)
# ============================================================================
if 'DELAI_POINTAGE_BAD' in df.columns and 'DELAI_SEJOUR' in df.columns:
    ax10 = fig.add_subplot(gs[3, 2:4])
    # Sample for performance
    df_sample = df[(df['DELAI_POINTAGE_BAD'] < 30) & (df['DELAI_SEJOUR'] < 50)].sample(
        min(5000, len(df)), random_state=42)
    ax10.scatter(df_sample['DELAI_POINTAGE_BAD'], df_sample['DELAI_SEJOUR'], 
                alpha=0.3, s=10, color='steelblue')
    
    # Add regression line
    z = np.polyfit(df_sample['DELAI_POINTAGE_BAD'].dropna(), 
                   df_sample['DELAI_SEJOUR'].dropna(), 1)
    p = np.poly1d(z)
    x_line = np.linspace(0, 30, 100)
    ax10.plot(x_line, p(x_line), "r--", linewidth=3, label='Trend')
    
    corr = df[['DELAI_POINTAGE_BAD', 'DELAI_SEJOUR']].corr().iloc[0, 1]
    ax10.set_xlabel('BAD Delay (days)', fontweight='bold')
    ax10.set_ylabel('Container Dwell Time (days)', fontweight='bold')
    ax10.set_title(f'BAD Delay vs Dwell Time (r={corr:.3f})', fontweight='bold')
    ax10.legend()
    ax10.grid(alpha=0.3)

# Save dashboard
output_path = Path('outputs/figures/comprehensive_dashboard.png')
output_path.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
print(f"\n✓ Dashboard saved: {output_path}")

print("\n" + "="*80)
print("✅ DASHBOARD CREATED SUCCESSFULLY!")
print("="*80)
print(f"\n📁 Location: {output_path.absolute()}")
print("\n💡 The dashboard is now displaying...")

# Show dashboard
plt.show()
