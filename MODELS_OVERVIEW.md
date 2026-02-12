# 🤖 Modèles IA du Projet - Vue d'Ensemble

## Architecture: 3 Agents Intelligents

```
┌─────────────────────────────────────────────────────────────┐
│                    FUSION AGENT                             │
│               (Orchestrateur Principal)                     │
│         Combine Vision + Documents + Décisions              │
└────────────┬─────────────────────────────┬──────────────────┘
             │                             │
    ┌────────▼────────┐          ┌────────▼─────────┐
    │  VISION AGENT   │          │ DOCUMENT AGENT   │
    │  Analyse Images │          │  Base de Savoirs │
    │  (OpenAI Vision)│          │  (PDFs → JSON)   │
    └─────────────────┘          └──────────────────┘
```

---

## 1️⃣ Vision Agent (vision_agent.py)

**Rôle**: Analyse les images de plantes avec intelligence artificielle

### Capacités
- 🔍 Détection du type de plante (tomate, orange, citron, autre)
- 🦠 Identification des maladies
- 📊 Score de confiance (0.0 - 1.0)
- 🩺 Extraction des symptômes visuels

### Méthodes Principales
```python
VisionDetectionAgent()
├── analyze_image(image_path, plant_type)
│   └── Analyse une seule image
├── batch_analyze(image_paths, plant_type) 
│   └── Analyse plusieurs images en lot
├── _create_analysis_prompt(plant_type)
│   └── Génère le prompt pour l'IA
└── _parse_vision_response(response_text)
    └── Parse la réponse de l'IA
```

### Configuration
- **Modèle**: GPT-4 Vision (via OpenAI API)
- **Fallback**: Mode limité sans API
- **Format d'entrée**: JPEG, PNG
- **Redimensionnement**: Auto (max 2048x2048)

---

## 2️⃣ Document Agent (document_agent.py)

**Rôle**: Extrait et structure les connaissances scientifiques des PDFs

### Capacités
- 📚 Extraction de texte depuis PDFs
- 🧬 Détection automatique des maladies dans les documents
- 🗂️ Construction de base de connaissances JSON
- 🔎 Requêtes intelligentes (exact + fuzzy matching)

### Méthodes Principales
```python
DocumentIntelligenceAgent()
├── process_pdf(pdf_path)
│   └── Traite un seul PDF
├── process_pdf_directory(pdf_directory)
│   └── Traite tous les PDFs d'un dossier
├── query_disease(disease_name)
│   └── Recherche une maladie dans la base
├── has_knowledge(disease_name)
│   └── Vérifie si une maladie est connue
└── get_statistics()
    └── Statistiques de la base de connaissances
```

### Données Extraites
Pour chaque maladie:
- 🏷️ **Nom** de la maladie
- 🩺 **Symptômes** (visuels et cliniques)
- 🦠 **Causes** (pathogènes, conditions)
- ⚕️ **Traitement** (fongicides, bio)
- 🛡️ **Prévention** (bonnes pratiques)
- 📖 **Source** (fichier PDF d'origine)

---

## 3️⃣ Fusion Agent (fusion_agent.py)

**Rôle**: Orchestre l'analyse complète et prend les décisions finales

### Capacités
- 🎯 Coordination Vision + Document
- 🧠 Fusion intelligente des résultats
- ⚠️ Détection des basses confiances (<70%)
- 📋 Génération de rapports complets
- 💡 Recommandations actionnables

### Pipeline Complet
```
Image → Vision Agent → Détection
          ↓
     Fusion Agent → Query Document Agent
          ↓
    Document Agent → Informations Scientifiques
          ↓
     Fusion Agent → Combine + Évalue
          ↓
    Rapport Final (JSON/Texte)
```

### Méthodes Principales
```python
FusionDecisionAgent()
├── analyze_plant(image_path, plant_type)
│   └── Pipeline complet d'analyse
├── batch_analyze(image_paths, plant_type)
│   └── Analyse en masse + statistiques
├── rebuild_knowledge_base(pdf_directory)
│   └── Reconstruit la base à partir des PDFs
└── get_system_status()
    └── État de tous les agents
```

### Seuils de Décision
- ✅ **Confiance ≥ 70%** → Détection validée
- ⚠️ **Confiance < 70%** → Marqué pour révision humaine
- ❓ **Maladie inconnue** → Utilise vision uniquement

---

## 📊 Statistiques du Système

| Composant | Fichier | Lignes | Taille |
|-----------|---------|--------|--------|
| Vision Agent | `vision_agent.py` | 261 | 9.7 KB |
| Document Agent | `document_agent.py` | 234 | 9.3 KB |
| Fusion Agent | `fusion_agent.py` | 243 | 9.3 KB |
| **Total Agents** | **3 fichiers** | **738 lignes** | **28.3 KB** |

---

## 🔧 Utilisation des Modèles

### Utilisation Directe d'un Agent

```python
# Vision Agent
from agents.vision_agent import VisionDetectionAgent

agent = VisionDetectionAgent()
result = agent.analyze_image("image.jpg", plant_type="tomato")
print(result)

# Document Agent
from agents.document_agent import DocumentIntelligenceAgent

doc_agent = DocumentIntelligenceAgent()
doc_agent.process_pdf_directory("data/pdfs")
info = doc_agent.query_disease("Early Blight")
print(info)

# Fusion Agent (Recommandé)
from agents.fusion_agent import FusionDecisionAgent

fusion = FusionDecisionAgent()
full_result = fusion.analyze_plant("image.jpg", plant_type="tomato")
print(full_result)
```

### Via CLI (Plus Simple)

```bash
# Analyser une image avec tous les agents
py main.py --image "tests/sample_images/fissuration/test_fissuration_1.jpeg" --plant tomato

# Batch analysis
py main.py --batch --directory "data/images/tomatoes/fissuration_eclatement"

# Reconstruire la base de connaissances
py main.py --rebuild

# Statut du système
py main.py --status
```

---

## 🎯 Workflow Complet

```
[Image de tomate] 
    ↓
[Vision Agent: "Détecte Fissuration avec 85% confiance"]
    ↓
[Fusion Agent: "Query Document Agent pour 'Fissuration'"]
    ↓
[Document Agent: "Trouve info dans PDFs"]
    ↓
[Fusion Agent: "Combine vision + science"]
    ↓
[Rapport Final]:
    - Plante: Tomate ✓
    - Maladie: Fissuration ✓
    - Confiance: 85% ✓
    - Symptômes: [craquelures, fentes radiales]
    - Causes: [variations eau, température]
    - Traitement: [irrigation régulière, mulching]
    - Prévention: [variétés résistantes]
    - Status: VALIDÉ (>70%)
```

---

## 🚀 Prochaines Étapes d'Utilisation

1. ⬜ Construire la base: `py main.py --rebuild`
2. ⬜ Tester un échantillon: `py main.py --image "tests/sample_images/fissuration/test_fissuration_1.jpeg" --plant tomato`
3. ⬜ Analyser tout le dataset: `py main.py --batch --directory "data/images/tomatoes"`

**Vos 787 images de tomates sont prêtes à être analysées par ces 3 modèles IA!** 🍅🤖
