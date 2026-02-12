# Datasets d'Images - Maladies de Tomates

## 📊 Datasets Organisés

### 1. Fissuration / Éclatement (Cracking/Splitting)
- **Emplacement**: `fissuration_eclatement/`
- **Nombre d'images**: 335 images
- **Description**: Images de tomates présentant des fissures et éclatements
- **Symptômes**: Fentes sur la peau, craquelures, ruptures de l'épiderme
- **Format**: JPEG

### 2. Nécrose des Tomates (Necrosis)
- **Emplacement**: `necrose/`
- **Nombre d'images**: 452 images
- **Description**: Images de tomates affectées par différents types de nécrose
- **Symptômes**: Tissus morts, zones noires ou brunes, dégradation cellulaire
- **Format**: JPEG

---

## 🎯 Utilisation avec le Système IA

### Analyse d'une image individuelle

```bash
# Analyser une image de fissuration
python main.py --image "data/images/tomatoes/fissuration_eclatement/WhatsApp Image 2026-01-28 at 18.46.35.jpeg" --plant tomato

# Analyser une image de nécrose
python main.py --image "data/images/tomatoes/necrose/WhatsApp Image 2026-02-11 at 15.14.49.jpeg" --plant tomato
```

### Analyse par lot (Batch)

```bash
# Analyser toutes les images de fissuration
python main.py --batch --directory "data/images/tomatoes/fissuration_eclatement" --output resultats_fissuration.json

# Analyser toutes les images de nécrose
python main.py --batch --directory "data/images/tomatoes/necrose" --output resultats_necrose.json

# Analyser TOUTES les images de tomates
python main.py --batch --directory "data/images/tomatoes" --output resultats_complet_tomates.json
```

---

## 📂 Structure du Répertoire

```
data/images/tomatoes/
├── fissuration_eclatement/     (335 images)
│   └── WhatsApp Image *.jpeg
├── necrose/                    (452 images)
│   └── WhatsApp Image *.jpeg
└── README.md                   (ce fichier)
```

---

## 🔬 Types de Maladies Détectables

Le système IA peut détecter les maladies de tomates suivantes:

1. **Early Blight** (Alternariose précoce)
2. **Late Blight** (Mildiou)
3. **Septoria Leaf Spot** (Taches foliaires)
4. **Bacterial Spot** (Taches bactériennes)
5. **Mosaic Virus** (Virus de la mosaïque)
6. **Leaf Mold** (Moisissure)
7. **Target Spot** (Taches cibles)
8. **Yellow Leaf Curl Virus** (Virus de l'enroulement)
9. **Healthy** (Sain)

---

## 📝 Notes

- **Total d'images**: 787 images de maladies de tomates
- **Source**: Images WhatsApp transférées depuis Downloads
- **Date d'organisation**: Février 2026
- **Qualité**: Images haute résolution (30-65 KB par image)

---

## ⚡ Prochaines Étapes

1. **Installer Python** (si pas encore fait): https://www.python.org/downloads/
2. **Installer les dépendances**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Configurer OpenAI API** (optionnel):
   - Créer fichier `.env`
   - Ajouter: `OPENAI_API_KEY=votre_clé_ici`
4. **Lancer les analyses**:
   ```bash
   python main.py --status  # Vérifier le système
   python main.py --batch --directory "data/images/tomatoes" --output resultats.json
   ```

---

## 🎨 Classification Automatique

Le système utilisera les trois agents IA:
1. **Vision Agent** → Analyse l'image et détecte la maladie
2. **Document Agent** → Cherche des informations scientifiques
3. **Fusion Agent** → Combine les deux sources et génère le rapport

**Note**: Les détections avec confiance < 70% seront automatiquement marquées pour révision humaine.
