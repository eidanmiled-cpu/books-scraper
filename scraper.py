import requests
import pandas as pd
from bs4 import BeautifulSoup

# 1. Récupérer la page
url = "https://books.toscrape.com"
response = requests.get(url, timeout=10)
response.raise_for_status()

# 2. Lire le HTML
soup = BeautifulSoup(response.content, "html.parser")

# 3. Extraire le titre complet et le prix de chaque livre
tableau = [["Nom", "Prix"]]
for a, p in zip(soup.select("h3 a"), soup.find_all(class_="price_color")):
    tableau.append([a.get("title"), p.get_text(strip=True)])

# 4. Mettre dans un DataFrame et exporter en Excel
df = pd.DataFrame(tableau[1:], columns=tableau[0])
df.to_excel("livres.xlsx", index=False)

print(df)
