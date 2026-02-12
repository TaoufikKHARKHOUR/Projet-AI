# Images de Test - Échantillons

Ce dossier contient des images d'échantillons pour tester rapidement le système IA.

## 📸 Images Disponibles

### Fissuration / Éclatement (3 images)
- `test_fissuration_1.jpeg`
- `test_fissuration_2.jpeg`
- `test_fissuration_3.jpeg`

### Nécrose (3 images)
- `test_necrose_1.jpeg`
- `test_necrose_2.jpeg`
- `test_necrose_3.jpeg`

---

## 🧪 Commandes de Test

### Test avec une seule image

```bash
# Tester avec une image de fissuration
python main.py --image "tests/sample_images/fissuration/test_fissuration_1.jpeg" --plant tomato

# Tester avec une image de nécrose
python main.py --image "tests/sample_images/necrose/test_necrose_1.jpeg" --plant tomato
```

### Test par lot

```bash
# Tester toutes les images de fissuration
python main.py --batch --directory "tests/sample_images/fissuration" --output test_results_fissuration.json

# Tester toutes les images de nécrose
python main.py --batch --directory "tests/sample_images/necrose" --output test_results_necrose.json

# Tester TOUTES les images d'échantillons
python main.py --batch --directory "tests/sample_images" --output test_results_all.json
```

---

## ✅ Utilisation

Ces images sont parfaites pour:
- ✅ Vérifier que le système fonctionne
- ✅ Tester l'API OpenAI Vision
- ✅ Valider la détection de maladies
- ✅ Développer et déboguer le code

**Note**: Une fois Python installé et les dépendances installées (`pip install -r requirements.txt`), utilisez ces images pour vos premiers tests!
