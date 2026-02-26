"""
Script pour générer toutes les figures EDA pour le rapport LaTeX
Génère des figures haute résolution (300 DPI) pour impression
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Configuration matplotlib pour haute qualité
plt.rcParams['figure.dpi'] = 300
plt.rcParams['savefig.dpi'] = 300
plt.rcParams['font.size'] = 10
plt.rcParams['font.family'] = 'serif'

# Créer dossier de sortie
output_dir = Path('outputs/figures_latex')
output_dir.mkdir(parents=True, exist_ok=True)

# Charger les données
print("Chargement des données...")
try:
    df = pd.read_csv('data/data.csv', sep=';', encoding='utf-8')
except:
    try:
        df = pd.read_csv('data/data.csv', encoding='utf-8')
    except:
        df = pd.read_csv('data/data.csv', encoding='latin-1')

# Nettoyer les noms de colonnes
df.columns = df.columns.str.strip().str.lstrip(';')

print(f"Dataset chargé: {len(df):,} enregistrements")
print(f"Colonnes: {list(df.columns)}")

# ============================================================================
# FIGURE 1: Distribution du Temps de Séjour
# ============================================================================
print("\n1. Génération: Distribution temps de séjour...")

fig, ax = plt.subplots(figsize=(10, 6))

if 'DELAI_SEJOUR' in df.columns:
    # Filtrer les valeurs extrêmes pour meilleure visualisation
    df_filtered = df[df['DELAI_SEJOUR'] < df['DELAI_SEJOUR'].quantile(0.95)]
    
    ax.hist(df_filtered['DELAI_SEJOUR'], bins=50, color='steelblue', 
            edgecolor='black', alpha=0.7)
    
    # Ajouter ligne de moyenne
    mean_val = df['DELAI_SEJOUR'].mean()
    ax.axvline(mean_val, color='red', linestyle='--', linewidth=2, 
               label=f'Moyenne: {mean_val:.1f} jours')
    
    # Ajouter ligne de médiane
    median_val = df['DELAI_SEJOUR'].median()
    ax.axvline(median_val, color='green', linestyle='--', linewidth=2,
               label=f'Médiane: {median_val:.1f} jours')
    
    ax.set_xlabel('Temps de Séjour (jours)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Nombre de Conteneurs', fontsize=12, fontweight='bold')
    ax.set_title('Distribution du Temps de Séjour des Conteneurs', 
                 fontsize=14, fontweight='bold')
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(output_dir / 'fig1_distribution_sejour.png', bbox_inches='tight')
    plt.close()
    print("   ✓ Sauvegardé: fig1_distribution_sejour.png")

# ============================================================================
# FIGURE 2: Box Plot Temps de Séjour
# ============================================================================
print("2. Génération: Box plot temps de séjour...")

fig, ax = plt.subplots(figsize=(10, 6))

if 'DELAI_SEJOUR' in df.columns:
    df_filtered = df[df['DELAI_SEJOUR'] < df['DELAI_SEJOUR'].quantile(0.95)]
    
    bp = ax.boxplot(df_filtered['DELAI_SEJOUR'], vert=True, patch_artist=True,
                    widths=0.5)
    
    # Colorer le boxplot
    bp['boxes'][0].set_facecolor('lightblue')
    bp['boxes'][0].set_alpha(0.7)
    
    ax.set_ylabel('Temps de Séjour (jours)', fontsize=12, fontweight='bold')
    ax.set_title('Boxplot - Détection des Valeurs Aberrantes', 
                 fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig(output_dir / 'fig2_boxplot_sejour.png', bbox_inches='tight')
    plt.close()
    print("   ✓ Sauvegardé: fig2_boxplot_sejour.png")

# ============================================================================
# FIGURE 3: BAD Delay vs Dwell Time (Scatter + Trendline)
# ============================================================================
print("3. Génération: Corrélation BAD delay vs Dwell time...")

fig, ax = plt.subplots(figsize=(10, 6))

if 'DELAI_POINTAGE_BAD' in df.columns and 'DELAI_SEJOUR' in df.columns:
    # Échantillon pour visualisation
    df_sample = df[
        (df['DELAI_POINTAGE_BAD'] < 30) & 
        (df['DELAI_SEJOUR'] < 50)
    ].sample(min(5000, len(df)), random_state=42)
    
    # Scatter plot
    ax.scatter(df_sample['DELAI_POINTAGE_BAD'], 
              df_sample['DELAI_SEJOUR'],
              alpha=0.3, s=10, color='steelblue')
    
    # Ligne de tendance
    z = np.polyfit(df_sample['DELAI_POINTAGE_BAD'], 
                   df_sample['DELAI_SEJOUR'], 1)
    p = np.poly1d(z)
    x_line = np.linspace(df_sample['DELAI_POINTAGE_BAD'].min(),
                        df_sample['DELAI_POINTAGE_BAD'].max(), 100)
    ax.plot(x_line, p(x_line), "r-", linewidth=2, label='Tendance linéaire')
    
    # Corrélation
    corr = df[['DELAI_POINTAGE_BAD', 'DELAI_SEJOUR']].corr().iloc[0, 1]
    
    ax.set_xlabel('Délai Pointage BAD (jours)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Temps de Séjour (jours)', fontsize=12, fontweight='bold')
    ax.set_title(f'Corrélation Délai BAD vs Temps de Séjour (r={corr:.3f})', 
                 fontsize=14, fontweight='bold')
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(output_dir / 'fig3_correlation_bad.png', bbox_inches='tight')
    plt.close()
    print("   ✓ Sauvegardé: fig3_correlation_bad.png")

# ============================================================================
# FIGURE 4: Performance des Terminaux
# ============================================================================
print("4. Génération: Performance des terminaux...")

fig, ax = plt.subplots(figsize=(10, 6))

if 'ID_TERMINAL' in df.columns and 'DELAI_SEJOUR' in df.columns:
    terminal_avg = df.groupby('ID_TERMINAL')['DELAI_SEJOUR'].mean().sort_values()
    
    # Couleurs: vert si < moyenne, rouge si > moyenne
    colors = ['green' if x < df['DELAI_SEJOUR'].mean() else 'red' 
              for x in terminal_avg.values]
    
    bars = ax.barh(range(len(terminal_avg)), terminal_avg.values, color=colors, alpha=0.7)
    ax.set_yticks(range(len(terminal_avg)))
    ax.set_yticklabels([f'Terminal {t}' for t in terminal_avg.index])
    
    # Ligne de moyenne générale
    mean_all = df['DELAI_SEJOUR'].mean()
    ax.axvline(mean_all, color='black', linestyle='--', linewidth=2,
               label=f'Moyenne globale: {mean_all:.1f}j')
    
    ax.set_xlabel('Temps de Séjour Moyen (jours)', fontsize=12, fontweight='bold')
    ax.set_title('Performance des Terminaux Portuaires', 
                 fontsize=14, fontweight='bold')
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3, axis='x')
    
    plt.tight_layout()
    plt.savefig(output_dir / 'fig4_performance_terminaux.png', bbox_inches='tight')
    plt.close()
    print("   ✓ Sauvegardé: fig4_performance_terminaux.png")

# ============================================================================
# FIGURE 5: Top 15 Pays par Délai Moyen
# ============================================================================
print("5. Génération: Analyse géographique (pays)...")

fig, ax = plt.subplots(figsize=(10, 7))

if 'ID_PAYS_CHARGEMENT' in df.columns and 'DELAI_SEJOUR' in df.columns:
    country_stats = df.groupby('ID_PAYS_CHARGEMENT')['DELAI_SEJOUR'].agg(['mean', 'count'])
    country_stats = country_stats[country_stats['count'] >= 100].sort_values('mean', ascending=False).head(15)
    
    colors = plt.cm.Reds(np.linspace(0.4, 0.9, len(country_stats)))
    
    bars = ax.barh(range(len(country_stats)), country_stats['mean'].values, color=colors)
    ax.set_yticks(range(len(country_stats)))
    ax.set_yticklabels([f'Pays {c}' for c in country_stats.index])
    
    ax.set_xlabel('Temps de Séjour Moyen (jours)', fontsize=12, fontweight='bold')
    ax.set_title('Top 15 Pays d\'Origine par Délai Moyen', 
                 fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3, axis='x')
    
    plt.tight_layout()
    plt.savefig(output_dir / 'fig5_analyse_pays.png', bbox_inches='tight')
    plt.close()
    print("   ✓ Sauvegardé: fig5_analyse_pays.png")

# ============================================================================
# FIGURE 6: Tendance Temporelle (Année par Année)
# ============================================================================
print("6. Génération: Tendance temporelle...")

fig, ax = plt.subplots(figsize=(10, 6))

if 'ANNEE' in df.columns and 'DELAI_SEJOUR' in df.columns:
    year_avg = df.groupby('ANNEE')['DELAI_SEJOUR'].mean()
    
    ax.plot(year_avg.index, year_avg.values, marker='o', linewidth=2, 
            markersize=8, color='purple')
    
    # Ajouter valeurs sur les points
    for x, y in zip(year_avg.index, year_avg.values):
        ax.text(x, y + 0.3, f'{y:.1f}j', ha='center', fontsize=9)
    
    ax.set_xlabel('Année', fontsize=12, fontweight='bold')
    ax.set_ylabel('Temps de Séjour Moyen (jours)', fontsize=12, fontweight='bold')
    ax.set_title('Évolution du Temps de Séjour (2020-2024)', 
                 fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(output_dir / 'fig6_tendance_annuelle.png', bbox_inches='tight')
    plt.close()
    print("   ✓ Sauvegardé: fig6_tendance_annuelle.png")

# ============================================================================
# FIGURE 7: Heatmap de Corrélation
# ============================================================================
print("7. Génération: Heatmap de corrélation...")

fig, ax = plt.subplots(figsize=(8, 6))

if 'DELAI_SEJOUR' in df.columns and 'DELAI_POINTAGE_BAD' in df.columns:
    # Sélectionner colonnes numériques pertinentes
    numeric_cols = ['DELAI_SEJOUR', 'DELAI_POINTAGE_BAD']
    if 'ANNEE' in df.columns:
        numeric_cols.append('ANNEE')
    
    corr_matrix = df[numeric_cols].corr()
    
    sns.heatmap(corr_matrix, annot=True, fmt='.3f', cmap='coolwarm', 
                center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8},
                ax=ax)
    
    ax.set_title('Matrice de Corrélation des Variables Numériques', 
                 fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(output_dir / 'fig7_heatmap_correlation.png', bbox_inches='tight')
    plt.close()
    print("   ✓ Sauvegardé: fig7_heatmap_correlation.png")

# ============================================================================
# FIGURE 8: Distribution Délai BAD
# ============================================================================
print("8. Génération: Distribution délai BAD...")

fig, ax = plt.subplots(figsize=(10, 6))

if 'DELAI_POINTAGE_BAD' in df.columns:
    df_filtered = df[df['DELAI_POINTAGE_BAD'] < df['DELAI_POINTAGE_BAD'].quantile(0.95)]
    
    ax.hist(df_filtered['DELAI_POINTAGE_BAD'], bins=40, color='coral', 
            edgecolor='black', alpha=0.7)
    
    mean_val = df['DELAI_POINTAGE_BAD'].mean()
    ax.axvline(mean_val, color='red', linestyle='--', linewidth=2,
               label=f'Moyenne: {mean_val:.1f} jours')
    
    ax.set_xlabel('Délai Pointage BAD (jours)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Nombre de Conteneurs', fontsize=12, fontweight='bold')
    ax.set_title('Distribution du Délai de Pointage BAD', 
                 fontsize=14, fontweight='bold')
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(output_dir / 'fig8_distribution_bad.png', bbox_inches='tight')
    plt.close()
    print("   ✓ Sauvegardé: fig8_distribution_bad.png")

print("\n" + "="*60)
print("✓ TOUTES LES FIGURES ONT ÉTÉ GÉNÉRÉES AVEC SUCCÈS!")
print(f"✓ Dossier: {output_dir.absolute()}")
print("✓ 8 figures haute résolution (300 DPI) prêtes pour LaTeX")
print("="*60)

# Générer un fichier de statistiques pour le rapport
print("\nGénération des statistiques pour le rapport...")

stats_file = output_dir / 'statistiques_rapport.txt'
with open(stats_file, 'w', encoding='utf-8') as f:
    f.write("STATISTIQUES POUR LE RAPPORT LATEX\n")
    f.write("="*60 + "\n\n")
    
    f.write(f"Nombre total d'enregistrements: {len(df):,}\n")
    
    if 'DELAI_SEJOUR' in df.columns:
        f.write(f"\nTEMPS DE SÉJOUR:\n")
        f.write(f"  Moyenne: {df['DELAI_SEJOUR'].mean():.2f} jours\n")
        f.write(f"  Médiane: {df['DELAI_SEJOUR'].median():.2f} jours\n")
        f.write(f"  Écart-type: {df['DELAI_SEJOUR'].std():.2f} jours\n")
        f.write(f"  Min: {df['DELAI_SEJOUR'].min():.2f} jours\n")
        f.write(f"  Max: {df['DELAI_SEJOUR'].max():.2f} jours\n")
        f.write(f"  Conteneurs >10j: {(df['DELAI_SEJOUR'] > 10).sum():,} ({(df['DELAI_SEJOUR'] > 10).mean()*100:.1f}%)\n")
    
    if 'DELAI_POINTAGE_BAD' in df.columns:
        f.write(f"\nDÉLAI BAD:\n")
        f.write(f"  Moyenne: {df['DELAI_POINTAGE_BAD'].mean():.2f} jours\n")
        f.write(f"  Médiane: {df['DELAI_POINTAGE_BAD'].median():.2f} jours\n")
    
    if 'DELAI_POINTAGE_BAD' in df.columns and 'DELAI_SEJOUR' in df.columns:
        corr = df[['DELAI_POINTAGE_BAD', 'DELAI_SEJOUR']].corr().iloc[0, 1]
        f.write(f"\nCORRÉLATION:\n")
        f.write(f"  BAD vs Séjour: r = {corr:.4f}\n")
    
    if 'ANNEE' in df.columns:
        f.write(f"\nPÉRIODE:\n")
        f.write(f"  Années: {df['ANNEE'].min()} - {df['ANNEE'].max()}\n")
    
    if 'ID_TERMINAL' in df.columns:
        f.write(f"\nTERMINAUX:\n")
        f.write(f"  Nombre de terminaux: {df['ID_TERMINAL'].nunique()}\n")

print(f"✓ Statistiques sauvegardées: {stats_file}")
