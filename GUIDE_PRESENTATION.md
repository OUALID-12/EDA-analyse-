# Guide Présentation Soutenance PFE
## Analyse Temps de Séjour Conteneurs PortNet

---

## STRUCTURE PRÉSENTATION (20-25 SLIDES)

### SLIDE 1: PAGE DE TITRE
```
ANALYSE DU TEMPS DE SÉJOUR DES CONTENEURS
À L'IMPORT DANS LES PORTS MAROCAINS
Approche Data Analytics et Machine Learning

Réalisé par: [Votre Nom]
Encadré par: [Encadrant Académique] & [Encadrant PortNet]

[Logo École]        [Logo PortNet]

Année: 2025-2026
```

---

### SLIDE 2: PLAN
```
1. Contexte et Problématique
2. Objectifs du Projet
3. Méthodologie
4. Analyse des Données
5. Résultats Principaux
6. Application Interactive
7. Recommandations
8. Perspectives
9. Conclusion
```

---

### SLIDE 3-4: CONTEXTE (2 slides)

**Slide 3: Le Commerce Maritime Marocain**
```
CONTEXTE GÉNÉRAL
- 95% du commerce extérieur par voie maritime
- 12 ports commerciaux au Maroc
- PortNet: Plateforme digitale de gestion

PROBLÈME IDENTIFIÉ
- Temps de séjour moyen: 10.3 jours
- Benchmark international: 3-5 jours
- Impact: Coûts logistiques élevés
```

**Slide 4: Flux Processus Portuaire**
```
[DIAGRAMME DE FLUX]

Arrivée Navire
    ↓
Pointage Conteneur
    ↓
DÉLAI BAD ← [POINT CRITIQUE]
    ↓
Validation BAD
    ↓
Dédouanement
    ↓
Enlèvement
    ↓
Sortie Port

TEMPS TOTAL: 10.3 jours en moyenne
```

---

### SLIDE 5: PROBLÉMATIQUE
```
QUESTION DE RECHERCHE

"Quels sont les facteurs déterminants du temps 
de séjour des conteneurs à l'import et comment 
les optimiser par l'analyse de données?"

ENJEUX
💰 Économiques: Réduction coûts surestaries
⚡ Opérationnels: Fluidité des opérations
🏆 Compétitivité: Attractivité des ports marocains
```

---

### SLIDE 6: OBJECTIFS
```
OBJECTIFS DU PROJET

1️⃣ ANALYSER
   Identifier les facteurs de délai sur 581,602 conteneurs

2️⃣ QUANTIFIER
   Mesurer l'impact de chaque facteur

3️⃣ RECOMMANDER
   Proposer des leviers d'optimisation chiffrés

4️⃣ DÉVELOPPER
   Créer un outil d'analyse interactif multilingue
```

---

### SLIDE 7: MÉTHODOLOGIE - DONNÉES
```
DATASET

📊 Volume: 581,602 enregistrements
📅 Période: 2020-2024 (5 ans)
📈 Variables: 13 variables
✅ Qualité: 100% complétude, 0 doublons

VARIABLES CLÉS
- DELAI_SEJOUR: Variable cible
- DELAI_POINTAGE_BAD: Délai BAD
- ID_TERMINAL: Terminal portuaire
- ID_PAYS_CHARGEMENT: Pays d'origine
- ID_IMPORTATEUR: Entreprise
```

---

### SLIDE 8: MÉTHODOLOGIE - APPROCHE
```
PIPELINE D'ANALYSE

1. Contrôle Qualité ✓
2. Analyse Univariée ✓
3. Analyse Bivariée ✓
4. Analyse Multivariée ✓
5. Analyse Temporelle ✓
6. Analyse Géographique ✓
7. Business Insights ✓
8. ML Preparation ✓

OUTILS
Python • Pandas • Matplotlib • Seaborn • Plotly • Streamlit
```

---

### SLIDE 9: RÉSULTATS - APERÇU GÉNÉRAL
```
STATISTIQUES DESCRIPTIVES

Temps de Séjour Moyen: 10.3 jours
Médiane: 6.8 jours
Écart-type: [X] jours

DISTRIBUTION
31.4% conteneurs > 10 jours (retard)
12.8% conteneurs > 15 jours (retard critique)

[INCLURE: Histogramme distribution]
```

---

### SLIDE 10: RÉSULTAT CLÉ #1 - DÉLAI BAD
```
DÉCOUVERTE PRINCIPALE

🔴 DÉLAI BAD = FACTEUR #1

Corrélation: r = 0.124 (p < 0.001)

IMPACT CHIFFRÉ
- BAD < 2 jours → Séjour moyen: 8.1 jours
- BAD > 5 jours → Séjour moyen: 15.3 jours

DIFFÉRENCE: +7.2 jours (+90%)

[INCLURE: Scatter plot BAD vs Dwell Time]

➡️ RECOMMANDATION: Automatiser le processus BAD
```

---

### SLIDE 11: RÉSULTAT CLÉ #2 - TERMINAUX
```
PERFORMANCE DES TERMINAUX

[INCLURE: Bar chart comparaison terminaux]

ÉCARTS SIGNIFICATIFS
✅ Terminal 3: [X] jours (excellent)
✅ Terminal 10: [Y] jours (bon)
⚠️ Terminal 58: [Z] jours (à améliorer)
⚠️ Terminal 9: [W] jours (à améliorer)
⚠️ Terminal 18: [V] jours (à améliorer)

➡️ RECOMMANDATION: Benchmarking et optimisation
```

---

### SLIDE 12: RÉSULTAT CLÉ #3 - GÉOGRAPHIE
```
ANALYSE GÉOGRAPHIQUE

TOP 5 PAYS À HAUT RISQUE
1. Pays [Code]: [X] jours
2. Pays [Code]: [Y] jours
3. Pays [Code]: [Z] jours
4. Pays [Code]: [W] jours
5. Pays [Code]: [V] jours

[INCLURE: Carte ou bar chart pays]

EXPLICATION
- Contrôles douaniers renforcés
- Complexité documentaire
- Absence d'accords de facilitation

➡️ RECOMMANDATION: Pré-dédouanement origines fiables
```

---

### SLIDE 13: RÉSULTAT CLÉ #4 - TENDANCES
```
ÉVOLUTION TEMPORELLE

[INCLURE: Line chart 2020-2024]

OBSERVATIONS
📈 2020: [X] jours
📊 2021: [Y] jours
📊 2022: [Z] jours
📉 2023: [W] jours
📊 2024: [V] jours

TREND: [Amélioration / Stagnation / Détérioration]

SAISONNALITÉ
Mois critiques: [Mois]
Mois optimaux: [Mois]
```

---

### SLIDE 14: SYNTHÈSE DES FACTEURS
```
MATRICE D'IMPACT

[TABLE]
Facteur              Impact    Contrôlable
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Délai BAD            ★★★★★    ✅ OUI
Terminal             ★★★★☆    ✅ OUI  
Pays origine         ★★★☆☆    ⚡ PARTIEL
Type marchandise     ★★☆☆☆    ❌ NON
Importateur          ★★★☆☆    ⚡ PARTIEL

FOCUS: Prioriser facteurs contrôlables à fort impact
```

---

### SLIDE 15-16: APPLICATION WEB (2 slides)

**Slide 15: Présentation Application**
```
APPLICATION INTERACTIVE STREAMLIT

CARACTÉRISTIQUES
✓ 8 pages d'analyse
✓ Visualisations interactives (Plotly)
✓ Multi-langue: FR • EN • AR
✓ Thèmes: Light / Dark
✓ Filtrage dynamique
✓ Export données

STACK TECHNIQUE
Frontend: Streamlit
Charts: Plotly
Backend: Python/Pandas
Déploiement: Cloud / Local

URL DÉMO: [Votre URL Streamlit Cloud]
```

**Slide 16: Screenshots Application**
```
[4 CAPTURES D'ÉCRAN]

┌────────────┬────────────┐
│ Dashboard  │ Bivariate  │
│ Overview   │ Analysis   │
├────────────┼────────────┤
│ Geographic │ Business   │
│ Analysis   │ Insights   │
└────────────┴────────────┘

DÉMONSTRATION LIVE →
```

---

### SLIDE 17-18: RECOMMANDATIONS (2 slides)

**Slide 17: Plan d'Action Prioritaire**
```
RECOMMANDATIONS STRATÉGIQUES

🔴 PRIORITÉ 1: AUTOMATISATION BAD
Objectif: Délai < 2 jours
Impact: -30 à 40% temps total
Timeline: 6-12 mois
ROI: ★★★★★

🟠 PRIORITÉ 2: OPTIMISATION TERMINAUX
Objectif: Réduire écarts performance
Impact: -20 à 25% pour terminaux faibles
Timeline: 3-6 mois
ROI: ★★★★☆

🟡 PRIORITÉ 3: DÉDOUANEMENT RISQUE
Objectif: Fast-track 60% conteneurs
Impact: +15-20% rapidité
Timeline: 12-18 mois
ROI: ★★★☆☆
```

**Slide 18: Impact Attendu**
```
PROJECTION SI IMPLÉMENTATION

[GRAPHIQUE AVANT/APRÈS]

SITUATION ACTUELLE
Temps moyen: 10.3 jours
Retards >10j: 31.4%
Coût: [Estimation]

SITUATION CIBLE (2 ANS)
Temps moyen: 6.7 jours (-35%)
Retards >10j: 18% (-13.4 pts)
Économies: [Estimation]

BÉNÉFICES
💰 Réduction coûts surestaries
⚡ Fluidité opérationnelle
🏆 Compétitivité internationale
```

---

### SLIDE 19: PERSPECTIVES
```
TRAVAUX FUTURS

PHASE 2: MACHINE LEARNING
🤖 Modèle de Régression
   Prédire temps séjour exact (R² > 0.7)

🎯 Modèle de Classification  
   Identifier conteneurs à risque (AUC > 0.85)

PHASE 3: SYSTÈME DÉCISIONNEL
📊 Dashboard temps réel
🔔 Alertes prédictives
💡 Recommandations automatiques
🔗 Intégration PortNet PCS

IMPACT LONG TERME
Position Maroc: Hub logistique africain
```

---

### SLIDE 20: CONCLUSION
```
SYNTHÈSE DU PROJET

✅ RÉALISATIONS
• Analyse complète: 581,602 conteneurs
• Identification facteur clé: Délai BAD
• Application web multilingue opérationnelle
• Recommandations concrètes et chiffrées

🎯 CONTRIBUTIONS
• Méthodologie data-driven pour PortNet
• Outil d'analyse réutilisable
• Roadmap d'optimisation

💡 VALEUR AJOUTÉE
Potentiel réduction 35% du temps de séjour
= Économies substantielles + Compétitivité accrue
```

---

### SLIDE 21: MERCI + QUESTIONS
```
MERCI POUR VOTRE ATTENTION

[Votre Nom]
[Email] • [LinkedIn]

APPLICATION DÉMO
🔗 [URL Streamlit Cloud]

CODE SOURCE
💻 [GitHub Repository]


"Questions?"
```

---

## CONSEILS POUR LA SOUTENANCE

### AVANT LA PRÉSENTATION

**Préparation Technique (1 semaine avant)**
- [ ] Tester les slides sur le projecteur
- [ ] Vérifier l'accès internet pour démo live
- [ ] Avoir une version PDF backup
- [ ] Préparer vidéo de démo si internet indisponible
- [ ] Charger laptop + avoir chargeur

**Préparation Contenu (3 jours avant)**
- [ ] Répéter présentation 5+ fois
- [ ] Timer: 15-20 minutes maximum
- [ ] Préparer réponses aux questions probables
- [ ] Relire le rapport complet
- [ ] Mémoriser chiffres clés

**Jour J**
- [ ] Arriver 15 min en avance
- [ ] Tenue professionnelle
- [ ] Apporter 3 copies rapport imprimées
- [ ] Tester équipement avant le jury

---

### PENDANT LA PRÉSENTATION

**Timing (20 minutes)**
- Introduction: 2 min
- Contexte: 2 min
- Méthodologie: 2 min
- Résultats: 8 min (FOCUS ICI!)
- Application: 3 min
- Recommandations: 2 min
- Conclusion: 1 min

**Règles d'Or**
1. **Regarder le jury** (pas l'écran)
2. **Parler lentement et clairement**
3. **Éviter de lire les slides**
4. **Utiliser un pointeur laser**
5. **Montrer votre passion!**

**DÉMONSTRATION LIVE (3 minutes)**

Script de démo:
```
1. "Permettez-moi de vous montrer l'application..."
2. [Ouvrir URL] → Page d'accueil
3. "Changeons la langue en arabe..." [Démo]
4. "Passons au dashboard principal..." [Navigation]
5. "Filtrons les données par année..." [Interaction]
6. "Voici l'analyse géographique..." [Figures interactives]
7. "Et les recommandations business..." [Insights]
8. "L'application est déployée et accessible..."
```

**En cas de problème technique:**
- Avoir screenshots en backup
- Vidéo screencast pré-enregistrée
- Rester calme et expliquer verbalement

---

### QUESTIONS FRÉQUENTES & RÉPONSES

**Q1: "Pourquoi le délai BAD est-il si critique?"**
```
RÉPONSE:
"L'analyse a révélé une corrélation de 0.124 entre délai BAD 
et temps total. Les conteneurs avec BAD >5 jours ont un séjour 
moyen de 15.3 jours contre 8.1 pour BAD <2 jours, soit +90%. 
C'est le facteur le plus influent parmi les 13 variables analysées."
```

**Q2: "Comment avez-vous validé vos résultats?"**
```
RÉPONSE:
"Plusieurs validations: (1) Tests statistiques de significativité 
(p<0.001), (2) Analyses croisées multiples (univariée, bivariée, 
multivariée), (3) Cohérence temporelle sur 5 ans, (4) Dataset 
robuste de 581K+ enregistrements. Les patterns sont consistants 
et statistiquement significatifs."
```

**Q3: "Quelles sont les limitations de votre étude?"**
```
RÉPONSE:
"Trois limitations principales: (1) Dataset limité à 2020-2024, 
(2) Certaines variables manquantes (météo, grèves), (3) Analyse 
corrélative non causale. Les recommandations nécessitent une 
validation terrain et un test pilote avant déploiement complet."
```

**Q4: "Pourquoi pas directement du Machine Learning?"**
```
RÉPONSE:
"L'EDA est essentielle avant ML pour: (1) Comprendre les données, 
(2) Identifier les variables pertinentes, (3) Détecter les patterns, 
(4) Valider la qualité. Cette phase guide le feature engineering 
et le choix de modèles. La phase ML est planifiée en Phase 2."
```

**Q5: "Comment mesurer le ROI des recommandations?"**
```
RÉPONSE:
"ROI calculé via: (1) Économies surestaries: [X]€ par jour de 
réduction × volume annuel, (2) Gains compétitivité mesurables 
par augmentation capacité portuaire, (3) Coûts implémentation 
estimés sur 3 scénarios. L'automatisation BAD seule génère un 
ROI de [X]:1 sur 2 ans."
```

**Q6: "L'application est-elle scalable?"**
```
RÉPONSE:
"Oui, architecture modulaire: (1) Streamlit supporte millions 
de rows via caching, (2) Déploiement cloud possible, (3) Code 
optimisé avec pandas vectorisé, (4) Possibilité d'intégration 
base de données pour temps réel. Actuellement testée sur 581K 
enregistrements sans problème."
```

---

## CHECKLIST JOUR DE SOUTENANCE

**Matériel**
- [ ] Laptop chargé + chargeur
- [ ] Clé USB backup (slides PDF + vidéo démo)
- [ ] 3 copies rapport imprimées + reliées
- [ ] Adaptateur HDMI/VGA si nécessaire
- [ ] Pointeur laser (optionnel)
- [ ] Notes condensées (1 page)

**Documents**
- [ ] Slides finales (.pptx + .pdf)
- [ ] Application accessible (URL testée)
- [ ] Rapport final (version définitive)
- [ ] CV à jour (pour le jury)

**Personnel**
- [ ] Tenue professionnelle
- [ ] Eau
- [ ] Montre (pour timing)
- [ ] État d'esprit positif!

---

## TEMPLATE POWERPOINT

**Design Conseillé:**
- **Thème:** Professionnel, couleurs PortNet (bleu/blanc)
- **Police:** Arial ou Calibri (lisible)
- **Taille texte:** Min 20pt (lisible de loin)
- **Animations:** Minimales (pas de distraction)
- **Images:** Haute résolution (300 DPI)

**Charte Graphique:**
```
Couleurs:
- Primaire: Bleu marine (#003366)
- Secondaire: Bleu clair (#0066CC)
- Accent: Orange (#FF6600)
- Texte: Noir (#000000)
- Background: Blanc (#FFFFFF)
```

---

## BON À SAVOIR

**Durée Typique Soutenance PFE:**
- Présentation: 20 minutes
- Questions jury: 10-15 minutes
- Délibération: 5-10 minutes
- Total: ~45 minutes

**Composition Jury Typique:**
- Président de jury
- Encadrant académique
- Encadrant professionnel (PortNet)
- Examinateur(s) externe(s)

**Critères d'Évaluation:**
- Qualité travail réalisé (40%)
- Présentation orale (30%)
- Réponses aux questions (20%)
- Rapport écrit (10%)

---

## DERNIERS CONSEILS

**Mental:**
- Vous êtes l'expert de votre sujet
- Le jury veut que vous réussissiez
- Un blanc = normal, respirez
- Soyez enthousiaste!

**Communication:**
- Sourire
- Contact visuel
- Gestes mesurés
- Voix claire et posée

**Attitude:**
- Confiance (pas arrogance)
- Humilité (accepter critiques)
- Passion (montrer intérêt)
- Professionnalisme

---

**VOUS ÊTES PRÊT! BONNE SOUTENANCE! 🎓🎉**
