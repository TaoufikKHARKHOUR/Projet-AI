# Documents Scientifiques - Base de Connaissances

Ce dossier contient des documents PDF scientifiques sur les maladies de tomates qui seront utilisés par le **Document Intelligence Agent** pour enrichir la base de connaissances.

## 📚 Documents Disponibles

### 1. Document_98454.pdf
- **Taille**: 474 KB
- **Type**: Document scientifique
- **Contenu**: Informations sur les maladies de tomates

### 2. M570_570_ECOLOGIE_2015.pdf
- **Taille**: 9.5 MB
- **Type**: Cours/Recherche en écologie
- **Contenu**: Écologie et maladies des plantes

### 3. These_CPCCM.pdf
- **Taille**: 9.8 MB
- **Type**: Thèse de doctorat
- **Contenu**: Recherche approfondie sur les maladies de tomates

---

## 🔍 Utilisation

### Construire la Base de Connaissances

Une fois Python et les dépendances installés, exécutez:

```bash
# Traiter tous les PDFs et construire la base de connaissances
python main.py --rebuild
```

Cette commande va:
1. Lire tous les fichiers PDF dans ce dossier
2. Extraire les informations sur les maladies (symptômes, causes, traitements)
3. Stocker les données dans `knowledge_base/disease_db.json`

### Interroger la Base de Connaissances

```bash
# Depuis la ligne de commande Python
python agents/document_agent.py query "Early Blight"
python agents/document_agent.py stats
```

---

## 🎯 Informations Extraites

Le système extrait automatiquement:
- **Nom de la maladie**
- **Symptômes** (visuels et cliniques)
- **Causes** (pathogènes, conditions favorables)
- **Facteurs de risque**
- **Traitement** (fongicides, méthodes biologiques)
- **Prévention** (rotation des cultures, espacement, etc.)

---

## 📊 Processus d'Extraction

```mermaid
graph LR
    A[PDFs] --> B[PDF Processor]
    B --> C[Text Extraction]
    C --> D[Disease Detection]
    D --> E[Knowledge Base JSON]
    E --> F[Document Agent]
```

---

## 🔧 Commandes Utiles

```bash
# Vérifier le statut du système
python main.py --status

# Reconstruire la base de connaissances
python main.py --rebuild

# Tester le Document Agent directement
python agents/document_agent.py process
python agents/document_agent.py stats
```

---

## 📝 Notes

- **Format supporté**: PDF uniquement
- **Encodage**: UTF-8
- **Traitement**: Extraction automatique avec pdfplumber
- **Stockage**: JSON structuré dans `knowledge_base/`

**Important**: Plus vous ajoutez de documents PDF scientifiques, plus la base de connaissances sera riche et précise!
