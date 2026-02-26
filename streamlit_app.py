"""
PortNet Container Dwell Time - Streamlit Web Application
Multi-language: English, Français, Arabic | Light/Dark Mode | No emojis
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# Page configuration
st.set_page_config(
    page_title="PortNet EDA Dashboard",
    page_icon="ship",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# TRANSLATIONS
# ============================================================
TRANSLATIONS = {
    'en': {
        'title': ' - Container Dwell Time Analysis',
        'subtitle': 'Final Year Engineering Project (PFE)',
        'objective': 'Objective: Reducing import container dwell time in Moroccan ports using Data Analytics and Machine Learning',
        'nav_title': 'Navigation',
        'select_analysis': 'Select Analysis',
        'dataset_info': 'Dataset Info',
        'records': 'Records',
        'years_label': 'Years',
        'terminals': 'Terminals',
        'language': 'Language',
        'theme': 'Theme',
        'light_mode': 'Light Mode',
        'dark_mode': 'Dark Mode',
        'home': 'Home',
        'dashboard_overview': 'Dashboard Overview',
        'univariate_analysis': 'Univariate Analysis',
        'bivariate_analysis': 'Bivariate Analysis',
        'geographic_analysis': 'Geographic Analysis',
        'temporal_analysis': 'Temporal Analysis',
        'business_insights_page': 'Business Insights',
        'multivariate_analysis_page': 'Multivariate Analysis',
        'ml_preparation_page': 'ML Preparation',
        'project_scope': 'Project Scope',
        'key_objectives': 'Key Objectives',
        'expected_impact': 'Expected Impact',
        'comprehensive_eda': 'Comprehensive EDA',
        'statistical_analysis': 'Statistical Analysis',
        'business_insights': 'Business Insights',
        'ml_preparation': 'ML Preparation',
        'identify_delay_drivers': 'Identify delay drivers',
        'optimize_bad_process': 'Optimize BAD process',
        'terminal_efficiency': 'Terminal efficiency',
        'risk_profiling': 'Risk profiling',
        'time_reduction': '30-40% time reduction',
        'automated_clearance': 'Automated clearance',
        'cost_savings': 'Cost savings',
        'improved_logistics': 'Improved logistics',
        'quick_statistics': 'Quick Statistics',
        'avg_dwell_time': 'Average Dwell Time',
        'median': 'Median',
        'delayed_containers': 'Delayed Containers >10d',
        'high_priority': 'High priority',
        'avg_bad_delay': 'Avg BAD Delay',
        'primary_driver': 'Primary driver',
        'total_containers': 'Total Containers',
        'shipments': 'shipments',
        'key_metrics': 'Key Metrics',
        'distributions': 'Distributions',
        'performance': 'Performance',
        'mean_dwell_time': 'Mean Dwell Time',
        'median_dwell_time': 'Median Dwell Time',
        'max_delay': 'Max Delay',
        'std_dev': 'Std Dev',
        'days': 'days',
        'dwell_time_distribution': 'Container Dwell Time Distribution',
        'dwell_time': 'Dwell Time',
        'mean': 'Mean',
        'box_plot': 'Dwell Time Box Plot',
        'bad_delay_distribution': 'BAD Delay Distribution',
        'bad_delay': 'BAD Delay',
        'terminal_performance': 'Terminal Performance Comparison',
        'terminal': 'Terminal',
        'target_variable': 'Target Variable: Container Dwell Time',
        'statistical_summary': 'Statistical Summary',
        'distribution_with_kde': 'Distribution Histogram',
        'box_plot_outliers': 'Box Plot - Outlier Detection',
        'categorical_variables': 'Categorical Variables',
        'select_variable': 'Select Variable',
        'show_top_n': 'Show Top N',
        'count': 'Count',
        'bad_delay_impact': 'BAD Delay Impact on Dwell Time',
        'key_finding': 'Key Finding',
        'correlation': 'Correlation',
        'strong': 'strong',
        'moderate': 'moderate',
        'correlation_text': 'BAD delay shows a {strength} positive correlation with container dwell time.',
        'group_analysis': 'Group Analysis',
        'group_by': 'Group By',
        'minimum_records': 'Minimum Records',
        'average_dwell_time_by': 'Average Dwell Time by',
        'country_origin_analysis': 'Country of Origin Analysis',
        'top_countries_delay': 'Top 15 Countries by Average Delay',
        'country_code': 'Country Code',
        'port_loading_analysis': 'Port of Loading Analysis',
        'top_ports_delay': 'Top 15 Ports by Average Delay',
        'port_code': 'Port Code',
        'year_over_year_trend': 'Year-over-Year Trend',
        'avg_dwell_time_trend': 'Average Dwell Time Trend Over Years',
        'year': 'Year',
        'select_years_compare': 'Select Years to Compare',
        'dwell_time_by_year': 'Dwell Time by Year',
        'container_volume_year': 'Container Volume by Year',
        'number_of_containers': 'Number of Containers',
        'kpis': 'Key Performance Indicators',
        'delayed_10d': 'Delayed >10d',
        'delayed_15d': 'Delayed >15d',
        'critical': 'Critical',
        'total_records': 'Total Records',
        'strategic_recommendations': 'Strategic Recommendations',
        'p1_title': 'Priority 1: BAD Process Automation',
        'p1_target': 'Target: Reduce BAD delay to <2 days',
        'p1_impact': 'Impact: -30 to 40% total time',
        'p1_impl': 'Implementation: Digital workflow, automated validation',
        'p2_title': 'Priority 2: Terminal Optimization',
        'p2_target': 'Target: Address congestion at worst terminals',
        'p2_impact': 'Impact: 20-25% efficiency improvement',
        'p2_impl': 'Implementation: Resource reallocation, best practices',
        'p3_title': 'Priority 3: Risk-Based Clearance',
        'p3_target': 'Target: Fast-track low-risk importers',
        'p3_impact': 'Impact: 15-20% faster for 60% of containers',
        'p3_impl': 'Implementation: Importer profiling, automated screening',
        'p4_title': 'Priority 4: Geographic Risk Management',
        'p4_target': 'Target: Pre-clearance for trusted origins',
        'p4_impact': 'Impact: Streamlined process for major partners',
        'p4_impl': 'Implementation: Bilateral agreements, advance docs',
        'mv_title': 'Multivariate Analysis',
        'mv_corr_heatmap': 'Correlation Heatmap',
        'mv_corr_desc': 'Pearson correlation between all numerical variables.',
        'mv_scatter_matrix': 'Scatter Matrix (Pair Plot)',
        'mv_scatter_desc': 'Pairwise relationships between key variables.',
        'mv_box_terminal': 'Dwell Time by Terminal and Year',
        'mv_box_desc': 'Interaction between terminal and year on dwell time.',
        'mv_group_heatmap': 'Average Dwell Time Heatmap: Terminal x Year',
        'mv_pivot_desc': 'Cross-tabulation of average dwell time (rows=terminals, cols=years).',
        'mv_select_vars': 'Select Variables for Scatter Matrix',
        'mv_bad_category': 'BAD Delay Category',
        'mv_low': 'Low (<2d)',
        'mv_medium': 'Medium (2-5d)',
        'mv_high': 'High (>5d)',
        'mv_cat_impact': 'BAD Category Impact on Dwell Time by Terminal',
        'marchandise_page': 'Merchandise Analysis',
        'marc_title': 'Merchandise (ID_MARCHANDISE) Analysis',
        'marc_top_n': 'Top N Merchandise by Avg Dwell Time',
        'marc_select_n': 'Number of merchandise to display',
        'marc_trend': 'Dwell Time Trend by Merchandise and Year',
        'marc_heatmap': 'Heatmap: Merchandise x Year',
        'marc_heatmap_desc': 'Average dwell time per merchandise type and year.',
        'marc_table': 'Detailed Statistics by Merchandise',
        'marc_select_merch': 'Filter by Merchandise (optional)',
        'marc_volume': 'Volume (shipments)',
        'marc_mean': 'Mean (days)',
        'marc_median': 'Median (days)',
        'marc_std': 'Std Dev',
        'marc_pct_delayed': '% Delayed >10d',
        'marc_info': 'Showing top merchandise types by average dwell time. Min. 100 records.',
        'feature_engineering': 'Feature Engineering Summary',
        'numerical_features': 'Numerical Features',
        'categorical_features': 'Categorical Features',
        'modeling_tasks': 'Modeling Tasks',
        'regression': 'Regression',
        'classification': 'Classification',
        'regression_desc': 'Regression: Predict Exact Dwell Time',
        'classification_desc': 'Classification: Predict Long Delays',
        'download_data': 'Download Processed Data',
        'generate_ml_dataset': 'Generate ML-Ready Dataset',
        'download_csv': 'Download CSV',
        'dataset_ready': 'Dataset ready for download!',
        'footer': 'PortNet Container Dwell Time Analysis | PFE 2026 | Optimizing Port Operations',
    },
    'fr': {
        'title': 'PortNet - Analyse du Temps de Sejour des Conteneurs',
        'subtitle': 'Projet de Fin d\'Etudes (PFE)',
        'objective': 'Objectif: Reduire le temps de sejour des conteneurs a l\'import dans les ports marocains par l\'analyse de donnees et le Machine Learning',
        'nav_title': 'Navigation',
        'select_analysis': 'Selectionner l\'analyse',
        'dataset_info': 'Info Dataset',
        'records': 'Enregistrements',
        'years_label': 'Annees',
        'terminals': 'Terminaux',
        'language': 'Langue',
        'theme': 'Theme',
        'light_mode': 'Mode Clair',
        'dark_mode': 'Mode Sombre',
        'home': 'Accueil',
        'dashboard_overview': 'Vue d\'ensemble',
        'univariate_analysis': 'Analyse Univariee',
        'bivariate_analysis': 'Analyse Bivariee',
        'geographic_analysis': 'Analyse Geographique',
        'temporal_analysis': 'Analyse Temporelle',
        'multivariate_analysis_page': 'Analyse Multivariee',
        'business_insights_page': 'Insights Business',
        'ml_preparation_page': 'Preparation ML',
        'project_scope': 'Portee du Projet',
        'key_objectives': 'Objectifs Cles',
        'expected_impact': 'Impact Attendu',
        'comprehensive_eda': 'EDA Complete',
        'statistical_analysis': 'Analyse Statistique',
        'business_insights': 'Insights Business',
        'ml_preparation': 'Preparation ML',
        'identify_delay_drivers': 'Identifier les causes de retard',
        'optimize_bad_process': 'Optimiser le processus BAD',
        'terminal_efficiency': 'Efficacite des terminaux',
        'risk_profiling': 'Profilage des risques',
        'time_reduction': 'Reduction 30-40% du temps',
        'automated_clearance': 'Dedouanement automatise',
        'cost_savings': 'Economies de couts',
        'improved_logistics': 'Logistique amelioree',
        'quick_statistics': 'Statistiques Rapides',
        'avg_dwell_time': 'Temps de Sejour Moyen',
        'median': 'Mediane',
        'delayed_containers': 'Conteneurs Retardes >10j',
        'high_priority': 'Haute priorite',
        'avg_bad_delay': 'Delai BAD Moyen',
        'primary_driver': 'Facteur principal',
        'total_containers': 'Total Conteneurs',
        'shipments': 'expeditions',
        'key_metrics': 'Metriques Cles',
        'distributions': 'Distributions',
        'performance': 'Performance',
        'mean_dwell_time': 'Temps de Sejour Moyen',
        'median_dwell_time': 'Temps de Sejour Median',
        'max_delay': 'Retard Max',
        'std_dev': 'Ecart Type',
        'days': 'jours',
        'dwell_time_distribution': 'Distribution du Temps de Sejour',
        'dwell_time': 'Temps de Sejour',
        'mean': 'Moyenne',
        'box_plot': 'Diagramme en Boite',
        'bad_delay_distribution': 'Distribution des Delais BAD',
        'bad_delay': 'Delai BAD',
        'terminal_performance': 'Comparaison Performance Terminaux',
        'terminal': 'Terminal',
        'target_variable': 'Variable Cible: Temps de Sejour',
        'statistical_summary': 'Resume Statistique',
        'distribution_with_kde': 'Histogramme Distribution',
        'box_plot_outliers': 'Detection Valeurs Aberrantes',
        'categorical_variables': 'Variables Categorielles',
        'select_variable': 'Selectionner Variable',
        'show_top_n': 'Afficher Top N',
        'count': 'Compte',
        'bad_delay_impact': 'Impact du Delai BAD sur le Temps de Sejour',
        'key_finding': 'Resultat Cle',
        'correlation': 'Correlation',
        'strong': 'forte',
        'moderate': 'moderee',
        'correlation_text': 'Le delai BAD montre une correlation positive {strength} avec le temps de sejour.',
        'group_analysis': 'Analyse par Groupe',
        'group_by': 'Grouper par',
        'minimum_records': 'Enregistrements Minimum',
        'average_dwell_time_by': 'Temps de Sejour Moyen par',
        'country_origin_analysis': 'Analyse Pays d\'Origine',
        'top_countries_delay': 'Top 15 Pays par Retard Moyen',
        'country_code': 'Code Pays',
        'port_loading_analysis': 'Analyse Port de Chargement',
        'top_ports_delay': 'Top 15 Ports par Retard Moyen',
        'port_code': 'Code Port',
        'year_over_year_trend': 'Tendance Annuelle',
        'avg_dwell_time_trend': 'Tendance du Temps de Sejour Moyen',
        'year': 'Annee',
        'select_years_compare': 'Selectionner Annees a Comparer',
        'dwell_time_by_year': 'Distribution par Annee',
        'container_volume_year': 'Volume de Conteneurs par Annee',
        'number_of_containers': 'Nombre de Conteneurs',
        'kpis': 'Indicateurs Cles de Performance',
        'delayed_10d': 'Retardes >10j',
        'delayed_15d': 'Retardes >15j',
        'critical': 'Critique',
        'total_records': 'Total Enregistrements',
        'strategic_recommendations': 'Recommandations Strategiques',
        'p1_title': 'Priorite 1: Automatisation BAD',
        'p1_target': 'Cible: Reduire delai BAD a <2 jours',
        'p1_impact': 'Impact: -30 a 40% temps total',
        'p1_impl': 'Mise en oeuvre: Workflow digital, validation automatisee',
        'p2_title': 'Priorite 2: Optimisation Terminaux',
        'p2_target': 'Cible: Reduire congestion terminaux',
        'p2_impact': 'Impact: Amelioration 20-25% efficacite',
        'p2_impl': 'Mise en oeuvre: Reallocation ressources, bonnes pratiques',
        'p3_title': 'Priorite 3: Dedouanement Risque',
        'p3_target': 'Cible: Voie rapide importateurs faible risque',
        'p3_impact': 'Impact: +15-20% rapidite pour 60% conteneurs',
        'p3_impl': 'Mise en oeuvre: Profilage importateurs, screening auto',
        'p4_title': 'Priorite 4: Gestion Risque Geographique',
        'p4_target': 'Cible: Pre-dedouanement origines fiables',
        'p4_impact': 'Impact: Processus simplifie partenaires majeurs',
        'p4_impl': 'Mise en oeuvre: Accords bilateraux, documentation avancee',
        'mv_title': 'Analyse Multivariee',
        'mv_corr_heatmap': 'Heatmap de Correlation',
        'mv_corr_desc': 'Correlation de Pearson entre toutes les variables numeriques.',
        'mv_scatter_matrix': 'Matrice de Nuages de Points',
        'mv_scatter_desc': 'Relations deux-a-deux entre les variables cles.',
        'mv_box_terminal': 'Temps de Sejour par Terminal et Annee',
        'mv_box_desc': 'Interaction terminal x annee sur le temps de sejour.',
        'mv_group_heatmap': 'Heatmap Temps Moyen: Terminal x Annee',
        'mv_pivot_desc': 'Tableau croise du temps de sejour moyen (lignes=terminaux, cols=annees).',
        'mv_select_vars': 'Selectionner Variables pour Matrice',
        'mv_bad_category': 'Categorie Delai BAD',
        'mv_low': 'Faible (<2j)',
        'mv_medium': 'Moyen (2-5j)',
        'mv_high': 'Eleve (>5j)',
        'mv_cat_impact': 'Impact Categorie BAD sur Sejour par Terminal',
        'marchandise_page': 'Analyse Marchandise',
        'marc_title': 'Analyse par Type de Marchandise (ID_MARCHANDISE)',
        'marc_top_n': 'Top N Marchandises par Temps de Sejour Moyen',
        'marc_select_n': 'Nombre de marchandises a afficher',
        'marc_trend': 'Evolution du Sejour par Marchandise et Annee',
        'marc_heatmap': 'Heatmap: Marchandise x Annee',
        'marc_heatmap_desc': 'Temps de sejour moyen par type de marchandise et annee.',
        'marc_table': 'Statistiques Detaillees par Marchandise',
        'marc_select_merch': 'Filtrer par Marchandise (optionnel)',
        'marc_volume': 'Volume (expeditions)',
        'marc_mean': 'Moyenne (jours)',
        'marc_median': 'Mediane (jours)',
        'marc_std': 'Ecart-type',
        'marc_pct_delayed': '% Retardes >10j',
        'marc_info': 'Affichage des principales marchandises par temps de sejour moyen. Min. 100 enregistrements.',
        'feature_engineering': 'Resume Ingenierie des Caracteristiques',
        'numerical_features': 'Caracteristiques Numeriques',
        'categorical_features': 'Caracteristiques Categorielles',
        'modeling_tasks': 'Taches de Modelisation',
        'regression': 'Regression',
        'classification': 'Classification',
        'regression_desc': 'Regression: Predire Temps de Sejour Exact',
        'classification_desc': 'Classification: Predire Retards Longs',
        'download_data': 'Telecharger Donnees Traitees',
        'generate_ml_dataset': 'Generer Dataset ML',
        'download_csv': 'Telecharger CSV',
        'dataset_ready': 'Dataset pret a telecharger!',
        'footer': 'Analyse Temps de Sejour PortNet | PFE 2026 | Optimisation Portuaire',
    },
    'ar': {
        'title': 'PortNet - تحليل وقت مكوث الحاويات',
        'subtitle': 'مشروع نهاية الدراسات (PFE)',
        'objective': 'الهدف: تقليل وقت مكوث الحاويات المستوردة في الموانئ المغربية باستخدام تحليل البيانات والتعلم الآلي',
        'nav_title': 'التنقل',
        'select_analysis': 'اختر التحليل',
        'dataset_info': 'معلومات البيانات',
        'records': 'السجلات',
        'years_label': 'السنوات',
        'terminals': 'المحطات',
        'language': 'اللغة',
        'theme': 'المظهر',
        'light_mode': 'وضع فاتح',
        'dark_mode': 'وضع داكن',
        'home': 'الرئيسية',
        'dashboard_overview': 'لوحة المعلومات',
        'univariate_analysis': 'تحليل أحادي المتغير',
        'bivariate_analysis': 'تحليل ثنائي المتغير',
        'geographic_analysis': 'التحليل الجغرافي',
        'temporal_analysis': 'التحليل الزمني',
        'multivariate_analysis_page': 'التحليل متعدد المتغيرات',
        'business_insights_page': 'رؤى الأعمال',
        'ml_preparation_page': 'إعداد التعلم الآلي',
        'project_scope': 'نطاق المشروع',
        'key_objectives': 'الأهداف الرئيسية',
        'expected_impact': 'الأثر المتوقع',
        'comprehensive_eda': 'تحليل استكشافي شامل',
        'statistical_analysis': 'التحليل الإحصائي',
        'business_insights': 'رؤى الأعمال',
        'ml_preparation': 'إعداد التعلم الآلي',
        'identify_delay_drivers': 'تحديد أسباب التأخير',
        'optimize_bad_process': 'تحسين عملية BAD',
        'terminal_efficiency': 'كفاءة المحطات',
        'risk_profiling': 'تصنيف المخاطر',
        'time_reduction': 'تقليل الوقت 30-40%',
        'automated_clearance': 'التخليص الآلي',
        'cost_savings': 'توفير التكاليف',
        'improved_logistics': 'تحسين اللوجستيات',
        'quick_statistics': 'إحصائيات سريعة',
        'avg_dwell_time': 'متوسط وقت المكوث',
        'median': 'الوسيط',
        'delayed_containers': 'الحاويات المتأخرة >10 أيام',
        'high_priority': 'أولوية عالية',
        'avg_bad_delay': 'متوسط تأخير BAD',
        'primary_driver': 'السبب الرئيسي',
        'total_containers': 'إجمالي الحاويات',
        'shipments': 'الشحنات',
        'key_metrics': 'المؤشرات الرئيسية',
        'distributions': 'التوزيعات',
        'performance': 'الأداء',
        'mean_dwell_time': 'متوسط وقت المكوث',
        'median_dwell_time': 'وسيط وقت المكوث',
        'max_delay': 'أقصى تأخير',
        'std_dev': 'الانحراف المعياري',
        'days': 'أيام',
        'dwell_time_distribution': 'توزيع وقت المكوث',
        'dwell_time': 'وقت المكوث',
        'mean': 'المتوسط',
        'box_plot': 'مخطط صندوقي',
        'bad_delay_distribution': 'توزيع تأخيرات BAD',
        'bad_delay': 'تأخير BAD',
        'terminal_performance': 'مقارنة أداء المحطات',
        'terminal': 'المحطة',
        'target_variable': 'المتغير المستهدف: وقت مكوث الحاويات',
        'statistical_summary': 'ملخص إحصائي',
        'distribution_with_kde': 'توزيع البيانات',
        'box_plot_outliers': 'كشف القيم الشاذة',
        'categorical_variables': 'المتغيرات الفئوية',
        'select_variable': 'اختر متغير',
        'show_top_n': 'عرض أعلى N',
        'count': 'العدد',
        'bad_delay_impact': 'تأثير تأخير BAD على وقت المكوث',
        'key_finding': 'النتيجة الرئيسية',
        'correlation': 'الارتباط',
        'strong': 'قوي',
        'moderate': 'معتدل',
        'correlation_text': 'يظهر تأخير BAD ارتباطًا إيجابيًا {strength} مع وقت المكوث.',
        'group_analysis': 'التحليل حسب المجموعة',
        'group_by': 'تجميع حسب',
        'minimum_records': 'الحد الأدنى للسجلات',
        'average_dwell_time_by': 'متوسط وقت المكوث حسب',
        'country_origin_analysis': 'تحليل بلد المنشأ',
        'top_countries_delay': 'أعلى 15 دولة حسب التأخير',
        'country_code': 'رمز البلد',
        'port_loading_analysis': 'تحليل ميناء الشحن',
        'top_ports_delay': 'أعلى 15 ميناء حسب التأخير',
        'port_code': 'رمز الميناء',
        'year_over_year_trend': 'الاتجاه السنوي',
        'avg_dwell_time_trend': 'اتجاه متوسط وقت المكوث',
        'year': 'السنة',
        'select_years_compare': 'اختر سنوات للمقارنة',
        'dwell_time_by_year': 'التوزيع حسب السنة',
        'container_volume_year': 'حجم الحاويات حسب السنة',
        'number_of_containers': 'عدد الحاويات',
        'kpis': 'مؤشرات الأداء الرئيسية',
        'delayed_10d': 'متأخر >10 أيام',
        'delayed_15d': 'متأخر >15 يوماً',
        'critical': 'حرج',
        'total_records': 'إجمالي السجلات',
        'strategic_recommendations': 'التوصيات الاستراتيجية',
        'p1_title': 'الأولوية 1: أتمتة عملية BAD',
        'p1_target': 'الهدف: تقليل تأخير BAD إلى <2 أيام',
        'p1_impact': 'الأثر: تقليل 30-40% من الوقت الإجمالي',
        'p1_impl': 'التنفيذ: سير عمل رقمي، تحقق آلي',
        'p2_title': 'الأولوية 2: تحسين المحطات',
        'p2_target': 'الهدف: معالجة ازدحام المحطات',
        'p2_impact': 'الأثر: تحسين الكفاءة 20-25%',
        'p2_impl': 'التنفيذ: إعادة توزيع الموارد',
        'p3_title': 'الأولوية 3: التخليص القائم على المخاطر',
        'p3_target': 'الهدف: مسار سريع للمستوردين منخفضي المخاطر',
        'p3_impact': 'الأثر: معالجة أسرع 15-20%',
        'p3_impl': 'التنفيذ: تصنيف المستوردين',
        'p4_title': 'الأولوية 4: إدارة المخاطر الجغرافية',
        'p4_target': 'الهدف: التخليص المسبق للمصادر الموثوقة',
        'p4_impact': 'الأثر: عملية مبسطة للشركاء الرئيسيين',
        'p4_impl': 'التنفيذ: اتفاقيات ثنائية',
        'mv_title': 'التحليل متعدد المتغيرات',
        'mv_corr_heatmap': 'خريطة الارتباط الحرارية',
        'mv_corr_desc': 'ارتباط بيرسون بين جميع المتغيرات الرقمية.',
        'mv_scatter_matrix': 'مصفوفة المبعثر',
        'mv_scatter_desc': 'العلاقات الزوجية بين المتغيرات الرئيسية.',
        'mv_box_terminal': 'وقت المكوث حسب المحطة والسنة',
        'mv_box_desc': 'تفاعل المحطة x السنة على وقت المكوث.',
        'mv_group_heatmap': 'خريطة متوسط المكوث: المحطة x السنة',
        'mv_pivot_desc': 'جدول متقاطع لمتوسط وقت المكوث.',
        'mv_select_vars': 'اختر المتغيرات للمصفوفة',
        'mv_bad_category': 'فئة تأخير BAD',
        'mv_low': 'منخفض (<يومان)',
        'mv_medium': 'متوسط (2-5 أيام)',
        'mv_high': 'مرتفع (>5 أيام)',
        'mv_cat_impact': 'تأثير فئة BAD على المكوث حسب المحطة',
        'marchandise_page': 'تحليل البضائع',
        'marc_title': 'تحليل نوع البضاعة (ID_MARCHANDISE)',
        'marc_top_n': 'أعلى N بضاعة حسب متوسط وقت المكوث',
        'marc_select_n': 'عدد البضائع للعرض',
        'marc_trend': 'تطور المكوث حسب البضاعة والسنة',
        'marc_heatmap': 'خريطة حرارية: البضاعة x السنة',
        'marc_heatmap_desc': 'متوسط وقت المكوث لكل نوع بضاعة وسنة.',
        'marc_table': 'إحصائيات مفصلة حسب البضاعة',
        'marc_select_merch': 'تصفية حسب البضاعة (اختياري)',
        'marc_volume': 'الحجم (شحنات)',
        'marc_mean': 'المتوسط (أيام)',
        'marc_median': 'الوسيط (أيام)',
        'marc_std': 'الانحراف المعياري',
        'marc_pct_delayed': '% متأخر >10 أيام',
        'marc_info': 'عرض أهم أنواع البضائع حسب متوسط وقت المكوث. الحد الأدنى 100 سجل.',
        'feature_engineering': 'ملخص هندسة الميزات',
        'numerical_features': 'الميزات الرقمية',
        'categorical_features': 'الميزات الفئوية',
        'modeling_tasks': 'مهام النمذجة',
        'regression': 'الانحدار',
        'classification': 'التصنيف',
        'regression_desc': 'الانحدار: التنبؤ بوقت المكوث الدقيق',
        'classification_desc': 'التصنيف: التنبؤ بالتأخيرات الطويلة',
        'download_data': 'تحميل البيانات المعالجة',
        'generate_ml_dataset': 'إنشاء مجموعة بيانات ML',
        'download_csv': 'تحميل CSV',
        'dataset_ready': 'مجموعة البيانات جاهزة للتحميل!',
        'footer': 'تحليل وقت مكوث الحاويات PortNet | PFE 2026 | تحسين العمليات البحرية',
    }
}

def t(key, lang='en', **kwargs):
    text = TRANSLATIONS.get(lang, TRANSLATIONS['en']).get(key, key)
    return text.format(**kwargs) if kwargs else text

# ============================================================
# SESSION STATE
# ============================================================
if 'language' not in st.session_state:
    st.session_state.language = 'en'
if 'theme' not in st.session_state:
    st.session_state.theme = 'light'

# ============================================================
# THEME CSS
# ============================================================
def apply_theme(theme):
    if theme == 'light':
        st.markdown("""
        <style>
        .stApp { background-color: #ffffff; color: #111111; }
        .main-header { font-size: 2.4rem; font-weight: bold; color: #003366; text-align: center; padding: 0.8rem 0; border-bottom: 3px solid #003366; margin-bottom: 1rem; }
        .insight-box { background-color: #e8f4f8; padding: 1rem; border-radius: 6px; border-left: 4px solid #2ecc71; margin: 0.8rem 0; }
        </style>""", unsafe_allow_html=True)
    else:
        st.markdown("""
        <style>
        .stApp { background-color: #0e1117; color: #fafafa; }
        .main-header { font-size: 2.4rem; font-weight: bold; color: #4fc3f7; text-align: center; padding: 0.8rem 0; border-bottom: 3px solid #4fc3f7; margin-bottom: 1rem; }
        .insight-box { background-color: #1e3a5f; padding: 1rem; border-radius: 6px; border-left: 4px solid #4caf50; margin: 0.8rem 0; }
        </style>""", unsafe_allow_html=True)

apply_theme(st.session_state.theme)

# ============================================================
# DATA LOADING
# ============================================================
@st.cache_data
def load_data():
    for sep in [';', ',']:
        for enc in ['utf-8', 'latin-1']:
            try:
                df = pd.read_csv('data/data.csv', sep=sep, encoding=enc)
                df.columns = df.columns.str.strip().str.lstrip(';')
                if len(df.columns) > 3:
                    return df
            except Exception:
                continue
    raise FileNotFoundError("Cannot read data/data.csv")

with st.spinner('Loading data...'):
    df = load_data()

lang = st.session_state.language

# ============================================================
# SIDEBAR
# ============================================================
st.sidebar.title(t('nav_title', lang))

lang_map = {'English': 'en', 'Francais': 'fr', 'Arabic': 'ar'}
sel_lang = st.sidebar.selectbox(t('language', lang), list(lang_map.keys()),
    index=list(lang_map.values()).index(st.session_state.language))
st.session_state.language = lang_map[sel_lang]
lang = st.session_state.language

theme_map = {t('light_mode', lang): 'light', t('dark_mode', lang): 'dark'}
sel_theme = st.sidebar.selectbox(t('theme', lang), list(theme_map.keys()),
    index=list(theme_map.values()).index(st.session_state.theme))
st.session_state.theme = theme_map[sel_theme]
apply_theme(st.session_state.theme)

st.sidebar.markdown("---")

pages = [t(k, lang) for k in ['dashboard_overview','univariate_analysis',
    'bivariate_analysis','multivariate_analysis_page','geographic_analysis',
    'temporal_analysis','marchandise_page']]
page = st.sidebar.radio(t('select_analysis', lang), pages)

yr_min = int(df['ANNEE'].min()) if 'ANNEE' in df.columns else 'N/A'
yr_max = int(df['ANNEE'].max()) if 'ANNEE' in df.columns else 'N/A'
st.sidebar.markdown("---")
st.sidebar.info(f"""
**{t('dataset_info', lang)}**
- {t('records', lang)}: {len(df):,}
- {t('years_label', lang)}: {yr_min} - {yr_max}
- {t('terminals', lang)}: {df['ID_TERMINAL'].nunique() if 'ID_TERMINAL' in df.columns else 'N/A'}
""")

# ============================================================
# DASHBOARD OVERVIEW
# ============================================================
if page == t('dashboard_overview', lang):
    st.title(t('dashboard_overview', lang))
    tab1, tab2, tab3 = st.tabs([t('key_metrics', lang), t('distributions', lang), t('performance', lang)])

    with tab1:
        if 'DELAI_SEJOUR' in df.columns:
            c1,c2,c3,c4 = st.columns(4)
            c1.metric(t('mean_dwell_time', lang), f"{df['DELAI_SEJOUR'].mean():.2f} {t('days',lang)}")
            c2.metric(t('median_dwell_time', lang), f"{df['DELAI_SEJOUR'].median():.2f} {t('days',lang)}")
            c3.metric(t('max_delay', lang), f"{df['DELAI_SEJOUR'].max():.0f} {t('days',lang)}")
            c4.metric(t('std_dev', lang), f"{df['DELAI_SEJOUR'].std():.2f} {t('days',lang)}")

            df95 = df[df['DELAI_SEJOUR'] < df['DELAI_SEJOUR'].quantile(0.95)]
            fig = px.histogram(df95, x='DELAI_SEJOUR', nbins=50,
                title=t('dwell_time_distribution', lang),
                labels={'DELAI_SEJOUR': f"{t('dwell_time',lang)} ({t('days',lang)})"},
                color_discrete_sequence=['steelblue'])
            fig.add_vline(x=df['DELAI_SEJOUR'].mean(), line_dash='dash',
                line_color='red', annotation_text=t('mean', lang))
            st.plotly_chart(fig, use_container_width=True)

    with tab2:
        c1, c2 = st.columns(2)
        with c1:
            if 'DELAI_SEJOUR' in df.columns:
                df95 = df[df['DELAI_SEJOUR'] < df['DELAI_SEJOUR'].quantile(0.95)]
                fig = px.box(df95, y='DELAI_SEJOUR', title=t('box_plot', lang),
                    labels={'DELAI_SEJOUR': f"{t('dwell_time',lang)} ({t('days',lang)})"})
                st.plotly_chart(fig, use_container_width=True)
        with c2:
            if 'DELAI_POINTAGE_BAD' in df.columns:
                df95b = df[df['DELAI_POINTAGE_BAD'] < df['DELAI_POINTAGE_BAD'].quantile(0.95)]
                fig = px.histogram(df95b, x='DELAI_POINTAGE_BAD', nbins=40,
                    title=t('bad_delay_distribution', lang),
                    labels={'DELAI_POINTAGE_BAD': f"{t('bad_delay',lang)} ({t('days',lang)})"},
                    color_discrete_sequence=['coral'])
                st.plotly_chart(fig, use_container_width=True)

    with tab3:
        if 'ID_TERMINAL' in df.columns and 'DELAI_SEJOUR' in df.columns:
            term_avg = df.groupby('ID_TERMINAL')['DELAI_SEJOUR'].mean().sort_values()
            glob_mean = df['DELAI_SEJOUR'].mean()
            fig = go.Figure(go.Bar(
                x=term_avg.values, y=[f"Terminal {x}" for x in term_avg.index],
                orientation='h',
                marker_color=['green' if v < glob_mean else 'red' for v in term_avg.values]))
            fig.update_layout(title=t('terminal_performance', lang),
                xaxis_title=f"{t('avg_dwell_time',lang)} ({t('days',lang)})",
                yaxis_title=t('terminal', lang), height=400)
            st.plotly_chart(fig, use_container_width=True)

            # Data table — Terminal stats
            term_stats = df.groupby('ID_TERMINAL')['DELAI_SEJOUR'].agg(
                Volume='count', Moyenne='mean', Mediane='median',
                Ecart_type='std', Maximum='max'
            ).round(2).reset_index()
            term_stats.columns = [t('terminal',lang), t('count',lang),
                t('mean_dwell_time',lang), t('median_dwell_time',lang),
                t('std_dev',lang), t('max_delay',lang)]
            term_stats[t('mean_dwell_time',lang)] = term_stats[t('mean_dwell_time',lang)].round(1)
            if 'DELAI_SEJOUR' in df.columns:
                pct = df.groupby('ID_TERMINAL').apply(
                    lambda x: (x['DELAI_SEJOUR'] > 10).mean() * 100).round(1).reset_index()
                pct.columns = [t('terminal',lang), '% > 10j']
                term_stats = term_stats.merge(pct, on=t('terminal',lang))
            st.dataframe(
                term_stats.sort_values(t('mean_dwell_time',lang), ascending=False)
                .style.background_gradient(subset=[t('mean_dwell_time',lang)], cmap='RdYlGn_r'),
                use_container_width=True, hide_index=True)

# ============================================================
# UNIVARIATE
# ============================================================
elif page == t('univariate_analysis', lang):
    st.title(t('univariate_analysis', lang))
    st.markdown(f"### {t('target_variable', lang)}")

    if 'DELAI_SEJOUR' in df.columns:
        c1,c2,c3 = st.columns(3)
        c1.metric(t('mean', lang), f"{df['DELAI_SEJOUR'].mean():.2f} {t('days',lang)}")
        c2.metric(t('median', lang), f"{df['DELAI_SEJOUR'].median():.2f} {t('days',lang)}")
        c3.metric(t('std_dev', lang), f"{df['DELAI_SEJOUR'].std():.2f} {t('days',lang)}")

        st.markdown(f"#### {t('statistical_summary', lang)}")
        st.dataframe(df['DELAI_SEJOUR'].describe().to_frame().T, use_container_width=True)

        c1, c2 = st.columns(2)
        with c1:
            fig = px.histogram(df, x='DELAI_SEJOUR', nbins=50, title=t('distribution_with_kde', lang))
            st.plotly_chart(fig, use_container_width=True)
        with c2:
            fig = px.box(df, y='DELAI_SEJOUR', title=t('box_plot_outliers', lang))
            st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.markdown(f"### {t('categorical_variables', lang)}")
    avail_cats = [c for c in ['ID_MARCHANDISE','ID_TERMINAL','ID_PAYS_CHARGEMENT',
                               'ID_PORT_CHARGEMENT','LMD_LMS'] if c in df.columns]
    if avail_cats:
        cat_var = st.selectbox(t('select_variable', lang), avail_cats)
        top_n = st.slider(t('show_top_n', lang), 5, 20, 10)
        vc = df[cat_var].value_counts().head(top_n)
        fig = px.bar(x=vc.index.astype(str), y=vc.values,
            title=f'Top {top_n} - {cat_var}', labels={'x': cat_var, 'y': t('count', lang)})
        st.plotly_chart(fig, use_container_width=True)

        # Data table — full frequency + dwell time stats per category value
        if 'DELAI_SEJOUR' in df.columns:
            cat_stats = df.groupby(cat_var)['DELAI_SEJOUR'].agg(
                Volume='count', Moyenne='mean', Mediane='median', Max='max'
            ).round(2).reset_index()
            cat_stats['% > 10j'] = df.groupby(cat_var).apply(
                lambda x: (x['DELAI_SEJOUR'] > 10).mean() * 100
            ).round(1).values
            cat_stats = cat_stats.sort_values('Volume', ascending=False)
            cat_stats.columns = [cat_var, t('count',lang), t('mean_dwell_time',lang),
                t('median_dwell_time',lang), t('max_delay',lang), '% > 10j']
            st.dataframe(
                cat_stats.style.background_gradient(subset=[t('mean_dwell_time',lang)], cmap='YlOrRd'),
                use_container_width=True, hide_index=True)

# ============================================================
# BIVARIATE
# ============================================================
elif page == t('bivariate_analysis', lang):
    st.title(t('bivariate_analysis', lang))
    st.markdown(f"### {t('bad_delay_impact', lang)}")

    if 'DELAI_POINTAGE_BAD' in df.columns and 'DELAI_SEJOUR' in df.columns:
        corr = df[['DELAI_POINTAGE_BAD','DELAI_SEJOUR']].corr().iloc[0,1]
        strength = t('strong', lang) if abs(corr) > 0.5 else t('moderate', lang)
        st.markdown(f"""
        <div class="insight-box">
        <strong>{t('key_finding', lang)}</strong><br>
        {t('correlation', lang)}: <strong>{corr:.3f}</strong><br>
        {t('correlation_text', lang, strength=strength)}
        </div>""", unsafe_allow_html=True)

        sample = df[(df['DELAI_POINTAGE_BAD']<30)&(df['DELAI_SEJOUR']<50)].sample(
            min(5000, len(df)), random_state=42)
        fig = px.scatter(sample, x='DELAI_POINTAGE_BAD', y='DELAI_SEJOUR', opacity=0.4,
            trendline='ols',
            title=f"{t('bad_delay_impact', lang)} (r={corr:.3f})",
            labels={'DELAI_POINTAGE_BAD': f"{t('bad_delay',lang)} ({t('days',lang)})",
                    'DELAI_SEJOUR': f"{t('dwell_time',lang)} ({t('days',lang)})"})
        st.plotly_chart(fig, use_container_width=True)

    st.markdown(f"### {t('group_analysis', lang)}")
    avail_groups = [c for c in ['ID_TERMINAL','ID_PAYS_CHARGEMENT',
                                 'ID_PORT_CHARGEMENT','ID_MARCHANDISE'] if c in df.columns]
    if avail_groups and 'DELAI_SEJOUR' in df.columns:
        grp = st.selectbox(t('group_by', lang), avail_groups)
        min_cnt = st.slider(t('minimum_records', lang), 10, 200, 50)
        grouped = df.groupby(grp)['DELAI_SEJOUR'].agg(['mean','count'])
        grouped = grouped[grouped['count'] >= min_cnt].sort_values('mean', ascending=False).head(15)
        fig = px.bar(x=grouped.index.astype(str), y=grouped['mean'],
            title=f"{t('average_dwell_time_by', lang)} {grp}",
            labels={'x': grp, 'y': f"{t('avg_dwell_time',lang)} ({t('days',lang)})"})
        st.plotly_chart(fig, use_container_width=True)

        # Data table — group stats
        grp_stats = df.groupby(grp)['DELAI_SEJOUR'].agg(
            Volume='count', Moyenne='mean', Mediane='median',
            Ecart_type='std', Max='max'
        ).round(2).reset_index()
        grp_stats['% > 10j'] = df.groupby(grp).apply(
            lambda x: (x['DELAI_SEJOUR'] > 10).mean() * 100
        ).round(1).values
        grp_stats = grp_stats[grp_stats['Volume'] >= min_cnt].sort_values('Moyenne', ascending=False)
        grp_stats.columns = [grp, t('count',lang), t('mean_dwell_time',lang),
            t('median_dwell_time',lang), t('std_dev',lang), t('max_delay',lang), '% > 10j']
        st.dataframe(
            grp_stats.style.background_gradient(subset=[t('mean_dwell_time',lang)], cmap='YlOrRd'),
            use_container_width=True, hide_index=True)

# ============================================================
# GEOGRAPHIC
# ============================================================
elif page == t('geographic_analysis', lang):
    st.title(t('geographic_analysis', lang))

    # --- Chart 1: Countries (horizontal) ---
    st.markdown(f"### {t('country_origin_analysis', lang)}")
    top_n_geo = st.slider(t('show_top_n', lang), 5, 30, 15, key='geo_n')
    if 'ID_PAYS_CHARGEMENT' in df.columns and 'DELAI_SEJOUR' in df.columns:
        cs = df.groupby('ID_PAYS_CHARGEMENT')['DELAI_SEJOUR'].agg(['mean','count'])
        cs = cs[cs['count'] >= 100].sort_values('mean', ascending=True).tail(top_n_geo)
        fig = px.bar(
            y=cs.index.astype(str), x=cs['mean'],
            orientation='h',
            title=t('top_countries_delay', lang),
            labels={'y': t('country_code', lang), 'x': f"{t('avg_dwell_time', lang)} ({t('days', lang)})"},
            color=cs['mean'], color_continuous_scale='Reds',
            text=cs['mean'].round(1)
        )
        fig.update_traces(textposition='outside')
        fig.update_layout(height=max(400, top_n_geo * 28), yaxis_title='', showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

        # Data table — Countries
        cs_all = df.groupby('ID_PAYS_CHARGEMENT')['DELAI_SEJOUR'].agg(
            Volume='count', Moyenne='mean', Mediane='median', Max='max'
        ).round(2).reset_index()
        cs_all['% > 10j'] = df.groupby('ID_PAYS_CHARGEMENT').apply(
            lambda x: (x['DELAI_SEJOUR'] > 10).mean() * 100
        ).round(1).values
        cs_all = cs_all[cs_all['Volume'] >= 100].sort_values('Moyenne', ascending=False)
        cs_all.columns = [t('country_code',lang), t('count',lang), t('mean_dwell_time',lang),
            t('median_dwell_time',lang), t('max_delay',lang), '% > 10j']
        st.dataframe(
            cs_all.style.background_gradient(subset=[t('mean_dwell_time',lang)], cmap='Reds'),
            use_container_width=True, hide_index=True)

    st.markdown("---")

    # --- Chart 2: Ports (horizontal) ---
    st.markdown(f"### {t('port_loading_analysis', lang)}")
    if 'ID_PORT_CHARGEMENT' in df.columns and 'DELAI_SEJOUR' in df.columns:
        ps = df.groupby('ID_PORT_CHARGEMENT')['DELAI_SEJOUR'].agg(['mean','count'])
        ps = ps[ps['count'] >= 100].sort_values('mean', ascending=True).tail(top_n_geo)
        fig = px.bar(
            y=ps.index.astype(str), x=ps['mean'],
            orientation='h',
            title=t('top_ports_delay', lang),
            labels={'y': t('port_code', lang), 'x': f"{t('avg_dwell_time', lang)} ({t('days', lang)})"},
            color=ps['mean'], color_continuous_scale='Blues',
            text=ps['mean'].round(1)
        )
        fig.update_traces(textposition='outside')
        fig.update_layout(height=max(400, top_n_geo * 28), yaxis_title='', showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

        # Data table — Ports
        ps_all = df.groupby('ID_PORT_CHARGEMENT')['DELAI_SEJOUR'].agg(
            Volume='count', Moyenne='mean', Mediane='median', Max='max'
        ).round(2).reset_index()
        ps_all['% > 10j'] = df.groupby('ID_PORT_CHARGEMENT').apply(
            lambda x: (x['DELAI_SEJOUR'] > 10).mean() * 100
        ).round(1).values
        ps_all = ps_all[ps_all['Volume'] >= 100].sort_values('Moyenne', ascending=False)
        ps_all.columns = [t('port_code',lang), t('count',lang), t('mean_dwell_time',lang),
            t('median_dwell_time',lang), t('max_delay',lang), '% > 10j']
        st.dataframe(
            ps_all.style.background_gradient(subset=[t('mean_dwell_time',lang)], cmap='Blues'),
            use_container_width=True, hide_index=True)
# ============================================================
elif page == t('temporal_analysis', lang):
    st.title(t('temporal_analysis', lang))
    if 'ANNEE' in df.columns and 'DELAI_SEJOUR' in df.columns:
        st.markdown(f"### {t('year_over_year_trend', lang)}")
        yr_avg = df.groupby('ANNEE')['DELAI_SEJOUR'].mean()
        fig = go.Figure(go.Scatter(x=yr_avg.index, y=yr_avg.values,
            mode='lines+markers', name=t('avg_dwell_time', lang),
            line=dict(color='purple', width=3), marker=dict(size=10)))
        fig.update_layout(title=t('avg_dwell_time_trend', lang),
            xaxis_title=t('year', lang),
            yaxis_title=f"{t('avg_dwell_time',lang)} ({t('days',lang)})",
            hovermode='x unified')
        st.plotly_chart(fig, use_container_width=True)

        sel_years = st.multiselect(t('select_years_compare', lang),
            sorted(df['ANNEE'].unique()), default=sorted(df['ANNEE'].unique())[:2])
        if sel_years:
            dff = df[df['ANNEE'].isin(sel_years)]
            c1, c2 = st.columns(2)
            with c1:
                fig = px.box(dff, x='ANNEE', y='DELAI_SEJOUR', title=t('dwell_time_by_year', lang))
                st.plotly_chart(fig, use_container_width=True)
            with c2:
                yc = dff['ANNEE'].value_counts().sort_index()
                fig = px.bar(x=yc.index, y=yc.values, title=t('container_volume_year', lang),
                    labels={'x': t('year',lang), 'y': t('number_of_containers',lang)})
                st.plotly_chart(fig, use_container_width=True)

        # Data table — Year summary
        yr_stats = df.groupby('ANNEE')['DELAI_SEJOUR'].agg(
            Volume='count', Moyenne='mean', Mediane='median',
            Ecart_type='std', Max='max'
        ).round(2).reset_index()
        yr_stats['% > 10j'] = df.groupby('ANNEE').apply(
            lambda x: (x['DELAI_SEJOUR'] > 10).mean() * 100
        ).round(1).values
        yr_stats.columns = [t('year',lang), t('count',lang), t('mean_dwell_time',lang),
            t('median_dwell_time',lang), t('std_dev',lang), t('max_delay',lang), '% > 10j']
        st.dataframe(
            yr_stats.style.background_gradient(subset=[t('mean_dwell_time',lang)], cmap='YlOrRd'),
            use_container_width=True, hide_index=True)

# ============================================================
# MARCHANDISE ANALYSIS
# ============================================================
elif page == t('marchandise_page', lang):
    st.title(t('marc_title', lang))
    st.info(t('marc_info', lang))

    if 'ID_MARCHANDISE' not in df.columns or 'DELAI_SEJOUR' not in df.columns:
        st.error('Column ID_MARCHANDISE or DELAI_SEJOUR not found in dataset.')
    else:
        # --- Aggregate per merchandise ---
        marc_agg = df.groupby('ID_MARCHANDISE').agg(
            volume=('DELAI_SEJOUR', 'count'),
            mean=('DELAI_SEJOUR', 'mean'),
            median=('DELAI_SEJOUR', 'median'),
            std=('DELAI_SEJOUR', 'std'),
        ).reset_index()
        marc_agg['pct_delayed'] = df.groupby('ID_MARCHANDISE').apply(
            lambda x: (x['DELAI_SEJOUR'] > 10).mean() * 100
        ).values
        marc_agg = marc_agg[marc_agg['volume'] >= 100].sort_values('mean', ascending=False)
        marc_agg['ID_MARCHANDISE'] = marc_agg['ID_MARCHANDISE'].astype(str)

        top_n = st.slider(t('marc_select_n', lang), 5, 30, 15)
        top_df = marc_agg.head(top_n)

        # --- CHART 1: Top N bar chart ---
        st.markdown(f"### {t('marc_top_n', lang)}")
        fig1 = px.bar(
            top_df, x='ID_MARCHANDISE', y='mean',
            color='mean', color_continuous_scale='Reds',
            error_y='std',
            labels={
                'ID_MARCHANDISE': 'ID_MARCHANDISE',
                'mean': f"{t('avg_dwell_time', lang)} ({t('days', lang)})",
            },
            title=t('marc_top_n', lang),
        )
        fig1.add_hline(y=df['DELAI_SEJOUR'].mean(), line_dash='dash',
                       line_color='blue',
                       annotation_text=t('mean', lang))
        st.plotly_chart(fig1, use_container_width=True)

        if 'ANNEE' in df.columns:
            # --- CHART 2: Line trend by year per top merchandise ---
            st.markdown(f"### {t('marc_trend', lang)}")
            top_ids = top_df['ID_MARCHANDISE'].tolist()
            df_top = df[df['ID_MARCHANDISE'].astype(str).isin(top_ids)].copy()
            df_top['ID_MARCHANDISE'] = df_top['ID_MARCHANDISE'].astype(str)
            trend = df_top.groupby(['ANNEE', 'ID_MARCHANDISE'])['DELAI_SEJOUR'].mean().reset_index()
            fig2 = px.line(
                trend, x='ANNEE', y='DELAI_SEJOUR', color='ID_MARCHANDISE',
                markers=True,
                labels={
                    'ANNEE': t('year', lang),
                    'DELAI_SEJOUR': f"{t('avg_dwell_time', lang)} ({t('days', lang)})",
                    'ID_MARCHANDISE': 'ID_MARCHANDISE',
                },
                title=t('marc_trend', lang),
            )
            fig2.update_layout(hovermode='x unified')
            st.plotly_chart(fig2, use_container_width=True)

            # --- CHART 3: Heatmap Merchandise x Year ---
            st.markdown(f"### {t('marc_heatmap', lang)}")
            st.caption(t('marc_heatmap_desc', lang))
            pivot_m = df_top.groupby(['ID_MARCHANDISE', 'ANNEE'])['DELAI_SEJOUR'].mean().unstack()
            pivot_m.columns = [str(c) for c in pivot_m.columns]
            fig3 = px.imshow(
                pivot_m,
                text_auto='.1f',
                color_continuous_scale='YlOrRd',
                title=t('marc_heatmap', lang),
                labels={
                    'x': t('year', lang),
                    'y': 'ID_MARCHANDISE',
                    'color': f"{t('avg_dwell_time', lang)} ({t('days', lang)})",
                },
                aspect='auto',
            )
            fig3.update_traces(textfont_size=11)
            st.plotly_chart(fig3, use_container_width=True)

        # --- TABLE: Detailed stats ---
        st.markdown(f"### {t('marc_table', lang)}")
        table_df = marc_agg.rename(columns={
            'ID_MARCHANDISE': 'ID_MARCHANDISE',
            'volume': t('marc_volume', lang),
            'mean': t('marc_mean', lang),
            'median': t('marc_median', lang),
            'std': t('marc_std', lang),
            'pct_delayed': t('marc_pct_delayed', lang),
        })
        # Filter selector
        all_merch = marc_agg['ID_MARCHANDISE'].tolist()
        sel_merch = st.multiselect(t('marc_select_merch', lang), all_merch)
        if sel_merch:
            table_df = table_df[table_df['ID_MARCHANDISE'].isin(sel_merch)]
        else:
            table_df = table_df.head(top_n)

        for col in [t('marc_mean', lang), t('marc_median', lang), t('marc_std', lang)]:
            table_df[col] = table_df[col].round(2)
        table_df[t('marc_pct_delayed', lang)] = table_df[t('marc_pct_delayed', lang)].round(1)
        st.dataframe(
            table_df.style.background_gradient(subset=[t('marc_mean', lang)], cmap='YlOrRd'),
            use_container_width=True, hide_index=True
        )

# ============================================================
# MULTIVARIATE ANALYSIS
# ============================================================
elif page == t('multivariate_analysis_page', lang):
    st.title(t('mv_title', lang))

    mv_tabs = st.tabs([
        t('mv_scatter_matrix', lang),
        t('mv_group_heatmap', lang),
    ])

    # --- TAB 1: Scatter Matrix ---
    with mv_tabs[0]:
        st.markdown(t('mv_scatter_desc', lang))
        avail_for_matrix = [c for c in ['DELAI_SEJOUR', 'DELAI_POINTAGE_BAD'] if c in df.columns]
        if len(avail_for_matrix) >= 2:
            color_col = 'ID_TERMINAL' if 'ID_TERMINAL' in df.columns else None
            sample_sm = df[avail_for_matrix + ([color_col] if color_col else [])].sample(
                min(3000, len(df)), random_state=42
            )
            if color_col:
                sample_sm[color_col] = sample_sm[color_col].astype(str)
            for col in avail_for_matrix:
                q95 = df[col].quantile(0.95)
                sample_sm = sample_sm[sample_sm[col] <= q95]
            fig = px.scatter_matrix(
                sample_sm,
                dimensions=avail_for_matrix,
                color=color_col,
                opacity=0.4,
                title=t('mv_scatter_matrix', lang),
            )
            fig.update_traces(diagonal_visible=False)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning('Not enough numerical columns for scatter matrix.')

    # --- TAB 2: Pivot Heatmap Terminal x Year ---
    with mv_tabs[1]:
        st.markdown(t('mv_pivot_desc', lang))
        if 'ID_TERMINAL' in df.columns and 'ANNEE' in df.columns and 'DELAI_SEJOUR' in df.columns:
            pivot = df.groupby(['ID_TERMINAL', 'ANNEE'])['DELAI_SEJOUR'].mean().unstack()
            pivot.index = [f'Terminal {i}' for i in pivot.index]
            pivot.columns = [str(c) for c in pivot.columns]
            fig = px.imshow(
                pivot,
                text_auto='.1f',
                color_continuous_scale='YlOrRd',
                title=t('mv_group_heatmap', lang),
                labels={
                    'x': t('year', lang),
                    'y': t('terminal', lang),
                    'color': f"{t('avg_dwell_time', lang)} ({t('days', lang)})"
                },
                aspect='auto'
            )
            fig.update_traces(textfont_size=13)
            st.plotly_chart(fig, use_container_width=True)
            st.dataframe(pivot.style.background_gradient(cmap='YlOrRd', axis=None),
                use_container_width=True)
        else:
            st.warning('Columns ID_TERMINAL, ANNEE or DELAI_SEJOUR not found.')



# ============================================================
# FOOTER
# ============================================================
st.markdown("---")
st.markdown(f"<div style='text-align:center;color:gray;'>{t('footer', lang)}</div>",
    unsafe_allow_html=True)
