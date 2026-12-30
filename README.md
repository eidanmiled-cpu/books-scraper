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
git clone [https://github.com/eidanmiled-cpu/](https://github.com/eidanmiled-cpu/)<nom-du-repo>.git
cd <nom-du-repo>
pip install requests beautifulsoup4 pandas openpyxl
