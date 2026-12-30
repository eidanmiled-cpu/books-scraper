# Books Scraper

Scraper Python qui extrait les données de 1 000 livres (50 pages) depuis [books.toscrape.com](https://books.toscrape.com), nettoie les prix et exporte le tout dans un fichier Excel structuré.

## Ce que fait le script

- Parcourt automatiquement les 50 pages du catalogue
- Récupère le titre complet et le prix de chaque livre
- Nettoie la devise et convertit les prix en `float`
- Génère un fichier Excel (`livres.xlsx`) prêt à être exploité

## Prérequis

- Python 3.10+
- Dépendances : `requests`, `beautifulsoup4`, `pandas`, `openpyxl`

## Installation

```bash
git clone https://github.com/eidanmiled-cpu/books-scraper.git
cd books-scraper
pip install -r requirements.txt
```

Ou, sans le fichier `requirements.txt` :

```bash
pip install requests beautifulsoup4 pandas openpyxl
```

## Utilisation

```bash
python scraper.py
```

Le script parcourt les 50 pages, puis crée le fichier `livres.xlsx` dans le dossier du projet. Le traitement prend quelques minutes.

## Exemple de résultat

| Titre | Prix |
|---|---|
| A Light in the Attic | 51.77 |
| Tipping the Velvet | 53.74 |
| Soumission | 50.10 |

Les prix sont convertis en nombres décimaux (`float`) : on peut donc les trier, les additionner ou calculer une moyenne directement dans Excel.

## Structure du projet

```
books-scraper/
├── scraper.py          # Script principal
├── requirements.txt    # Dépendances
├── livres.xlsx         # Fichier généré
└── README.md
```

## Bonnes pratiques

- Le site `books.toscrape.com` est un site d'entraînement conçu pour le scraping, sans données personnelles.
- Le script fait une courte pause entre les pages pour ne pas surcharger le serveur.
- Avant de scraper un autre site, vérifier ses conditions d'utilisation et son fichier `robots.txt`.

## Idées d'amélioration

- Récupérer aussi la note, la disponibilité et la catégorie de chaque livre
- Ajouter un export CSV
- Gérer les erreurs réseau avec des nouvelles tentatives automatiques
- Ajouter des graphiques (prix moyen par catégorie)

## Auteur

[eidanmiled-cpu](https://github.com/eidanmiled-cpu)

