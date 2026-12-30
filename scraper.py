import requests
import pandas as pd
from bs4 import BeautifulSoup
from openpyxl.workbook import Workbook

url_html = ""
for k in range(1, 51):
    url = f"https://books.toscrape.com/catalogue/page-{k}.html"
    url_page = requests.get(url, timeout=10)
    url_html += url_page.text

soup = BeautifulSoup(url_html, "html.parser")
prix = soup.find_all(class_="price_color")
prix_text = [p.get_text(strip=True) for p in prix]
prix_floats = [float(p.replace("Â£", "").strip()) for p in prix_text]

tableau = [["Nom", "Prix"]]
for a, p in zip(soup.select("h3 a"), prix_floats):
    tableau.append([a.get("title"), p])

df = pd.DataFrame(tableau[1:], columns=tableau[0])
df.to_excel("livres.xlsx", index=False)
