let a=2
a=2
a+2
import requests
request.get('books.toscrape.com')
requests.get('books.toscrape.com')
requests.get('https://books.toscrape.com')
import requests
a=requests('https://books.toscrape.com/')
a=requests.get('https://books.toscrape.com/')
html=a.content
print(html)
soup = BeautifulSoup(html,"html.parser")
import requests
import request
import requests
import requests
import requests
import requests
import requests
page = requests.get(https://books.toscrape.com')
page = requests.get("https://books.toscrape.com")
page.raise_for_status()
print(page.raise_for_status())
print(page)
soup=BeautfulSoup(page.content, "html.parser")
from bs4 import BeautifulSoup
print(page)
 import requests
import requests
from bs4 import BeautifulSoup
import requests
from bs4 import BeautifulSoup
page = requests.get(https://books.toscrape.com')
page = requests.get("https://books.toscrape.com")
soup=BeautfulSoup(page.content, "html.parser")
soup=BeautifulSoup(page.content, "html.parser")
prix=soup.find_all(class_="price_color")
for p in prix: print(p.get_text(strip=True))
nom=soup.find_all(a)
nom=soup.find_all("a")
print(nom)
for a in nom: print(a.get_text(strip=True))
tab={}
tab={prix,nom}
tab={(prix),(nom)}
tab=[prix, nom]
import pandas as pd
print(prix)
import requests; from bs4 import BeautifulSoup; url = "https://books.toscrape.com"; response = requests.get(url); response.raise_for_status(); soup = BeautifulSoup(response.content, "html.parser"); prix = soup.find_all(class_="price_color"); [print(p.get_text(strip=True)) for p in prix]
nom=soup.find_all("a")
nom_cvs
nom_cvs=
for a in nom : nom_cvs(a.get_text(strip=True))
print(nom_cvs)
for a in nom : nom_cvs=(a.get_text(strip=True))
print(nom_cvs)
tableau=[["Nom","Prix"]]
for a, p  in zip(soup.select("h a"),soup.find_all(class_="price_color)):tableau.append([a.get("title"),p get_text(strip=True)])
for a, p  in zip(soup.select("h3 a"),soup.find_all(class_="price_color")):tableau.append([a.get("title"),p.get_text(strip=True)])
print(tableau)
import pandas as pd
df=pd.DataFrame({'Nom,prix':tableau)
df=pd.DataFrame({'Nom,prix':tableau})
writer = pd.ExcelWriter("pandas_table.xlsx", engine='xlswriter')
writer = pd.ExcelWriter("pandas_table.xlsx", engine='xlsxwriter')
print(tableau)
import bs4 BeautifulSoup
import bs4 import BeautifulSoup
from bs4 import BeautifulSoup
import requests
page = requests.get("https://books.toscrape.com")
page.raise_for_status()
print(page)
soup=BeautifulSoup(page.content , "html.parser")
for a,p in zip(soup.select("h3 a"),soup.find_all(class_="price_color")):tableau.apppend([a.get("title),p.get_text(strip=True)])
for a,p in zip(soup.select("h3 a"),soup.find_all(class_="price_color")):tableau.apppend([a.get("title"),p.get_text(strip=True)])
tableau=[["Nom" ,"Prix"]]
for a,p in zip(soup.select("h3 a"),soup.find_all(class_="price_color")):tableau.apppend([a.get("title"),p.get_text(strip=True)])

for a,p in zip(soup.select("h3 a"),soup.find_all(class_="price_color")):tableau.append([a.get("title"),p.get_text(strip=True)])

print(tableau)
import panda as pd
import pandas as pd
df=pd.DataFrame({'Nom, Prix':tableau})
writer =pd.ExcelWriter("pandas_table.xlsx", engine='xlsxwriter')
df.to_excel(writer, sheet_name='Sheet1', startrow=1,header=False,index=False)
workbook=writer.book
worksheet= writer.sheets['Sheet1']
(max_row,max_col)=df.shape
column_settings=[] for header in df.columns: column_settings.append({'header': header})
column_settings=[]
for header in df.columns: column_settings.append({'header': header})
worksheet.add_table(0,0 ,max_row, max_col -1,{'columns':column_settings})
df =pd.DataFrame(tableau[1:], columns=tableau[0])
df.to_excel("livres.xlsx", index=False)
df.to_excel("livres.xlsx", index=False)
import os
os.startfile("livres.xlsx")

import os
os.getcwd()

import shutil
os.makedirs("books-scraper", exist_ok=True)
shutil.copy2("livres.xlsx", "books-scraper/livres.xlsx")
os.chdir("books-scraper")
os.getcwd()

import subprocess
subprocess.run(["notepad", "scraper.py"])
import subprocess






subprocess.run(["notepad", "scraper.py"])

 
 
  
dexxexexex
                                                                                                        ^
SyntaxError: unterminated string literal (detected at line 1)
>>> for a, p  in zip(soup.select("h3 a"),soup.find_all(class_="price_color")):tableau.append([a.get("\
title"),p.get_text(strip=True)])
...
>>> print(tableau)
[['Nom', 'Prix'], ['A Light in the Attic', '£51.77'], ['Tipping the Velvet', '£53.74'], ['Soumission', '£50.10'], ['Sharp Objects', '£47.82'], ['Sapiens: A Brief History of Humankind', '£54.23'], ['The Requiem Red', '£22.65'], ['The Dirty Little Secrets of Getting Your Dream Job', '£33.34'], ['The Coming Woman: A Novel Based on the Life of the Infamous Feminist, Victoria Woodhull', '£17.93'], ['The Boys in the Boat: Nine Americans and Their Epic Quest for Gold at the 1936 Berlin Olympics', '£22.60'], ['The Black Maria', '£52.15'], ['Starving Hearts (Triangular Trade Trilogy, #1)', '£13.99'], ["Shakespeare's Sonnets", '£20.66'], ['Set Me Free', '£17.46'], ["Scott Pilgrim's Precious Little Life (Scott Pilgrim #1)", '£52.29'], ['Rip it Up and Start Again', '£35.02'], ['Our Band Could Be Your Life: Scenes from the American Indie Underground, 1981-1991', '£57.25'], ['Olio', '£23.88'], ['Mesaerion: The Best Science Fiction Stories 1800-1849', '£37.59'], ['Libertarianism for Beginners', '£51.33'], ["It's Only the Himalayas", '£45.17']]
>>> import pandas as pd
>>>
>>>
>>> df=pd.DataFrame({'Nom,prix':tableau)
  File "<python-input-17>", line 1
    df=pd.DataFrame({'Nom,prix':tableau)
                                       ^
SyntaxError: closing parenthesis ')' does not match opening parenthesis '{'
>>> df=pd.DataFrame({'Nom,prix':tableau})
>>> writer = pd.ExcelWriter("pandas_table.xlsx", engine='xlswriter')
Traceback (most recent call last):
  File "C:\Users\eidan\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\io\excel\_util.py", line 100, in get_writer
    return _writers[engine_name]
           ~~~~~~~~^^^^^^^^^^^^^
KeyError: 'xlswriter'
The above exception was the direct cause of the following exception:
Traceback (most recent call last):
  File "<python-input-19>", line 1, in <module>
    writer = pd.ExcelWriter("pandas_table.xlsx", engine='xlswriter')
  File "C:\Users\eidan\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\io\excel\_base.py", line 1241, in __new__
    cls = get_writer(engine)  # type: ignore[assignment]
  File "C:\Users\eidan\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\io\excel\_util.py", line 102, in get_writer
    raise ValueError(f"No Excel writer '{engine_name}'") from err
ValueError: No Excel writer 'xlswriter'
>>> writer = pd.ExcelWriter("pandas_table.xlsx", engine='xlsxwriter')
Traceback (most recent call last):
  File "<python-input-20>", line 1, in <module>
    writer = pd.ExcelWriter("pandas_table.xlsx", engine='xlsxwriter')
  File "C:\Users\eidan\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\io\excel\_xlsxwriter.py", line 199, in __init__
    from xlsxwriter import Workbook
ModuleNotFoundError: No module named 'xlsxwriter'
>>> quit
PS C:\Users\eidan> python -m pip install XlsxWriter
Collecting XlsxWriter
  Downloading xlsxwriter-3.3.6-py3-none-any.whl.metadata (3.2 kB)
Downloading xlsxwriter-3.3.6-py3-none-any.whl (194 kB)
Installing collected packages: XlsxWriter
Successfully installed XlsxWriter-3.3.6
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: python.exe -m pip install --upgrade pip
PS C:\Users\eidan> python
Python 3.13.17 (tags/v3.13.17:64e080d, Oct 21 2026, 14:08:53) [MSC v.1944 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>> print(tableau)
Traceback (most recent call last):
  File "<python-input-0>", line 1, in <module>
    print(tableau)
          ^^^^^^^
NameError: name 'tableau' is not defined
>>> import bs4 BeautifulSoup
  File "<python-input-1>", line 1
    import bs4 BeautifulSoup
               ^^^^^^^^^^^^^
SyntaxError: invalid syntax
>>> import bs4 import BeautifulSoup
  File "<python-input-2>", line 1
    import bs4 import BeautifulSoup
               ^^^^^^
SyntaxError: invalid syntax
>>> from bs4 import BeautifulSoup
>>> import requests
>>> page = requests.get("https://books.toscrape.com")
>>> page.raise_for_status()
>>> print(page)
<Response [200]>
>>> soup=BeautifulSoup(page.content , "html.parser")
>>> for a,p in zip(soup.select("h3 a"),soup.find_all(class_="price_color")):tableau.apppend([a.get("ti\
tle),p.get_text(strip=True)])
  File "<python-input-9>", line 1
    for a,p in zip(soup.select("h3 a"),soup.find_all(class_="price_color")):tableau.apppend([a.get("title),p.get_text(strip=True)])
                                                                                                   ^
SyntaxError: unterminated string literal (detected at line 1)
>>> for a,p in zip(soup.select("h3 a"),soup.find_all(class_="price_color")):tableau.apppend([a.get("ti\
tle"),p.get_text(strip=True)])
...
Traceback (most recent call last):
  File "<python-input-10>", line 1, in <module>
    for a,p in zip(soup.select("h3 a"),soup.find_all(class_="price_color")):tableau.apppend([a.get("title"),p.get_text(strip=True)])
                                                                            ^^^^^^^
NameError: name 'tableau' is not defined
>>> tableau=[["Nom" ,"Prix"]]
>>> for a,p in zip(soup.select("h3 a"),soup.find_all(class_="price_color")):tableau.apppend([a.get("ti\
tle"),p.get_text(strip=True)])
...
Traceback (most recent call last):
  File "<python-input-12>", line 1, in <module>
    for a,p in zip(soup.select("h3 a"),soup.find_all(class_="price_color")):tableau.apppend([a.get("title"),p.get_text(strip=True)])
                                                                            ^^^^^^^^^^^^^^^
AttributeError: 'list' object has no attribute 'apppend'. Did you mean: 'append'?
>>> for a,p in zip(soup.select("h3 a"),soup.find_all(class_="price_color")):tableau.append([a.get("tit\
le"),p.get_text(strip=True)])
...
>>> print(tableau)
[['Nom', 'Prix'], ['A Light in the Attic', '£51.77'], ['Tipping the Velvet', '£53.74'], ['Soumission', '£50.10'], ['Sharp Objects', '£47.82'], ['Sapiens: A Brief History of Humankind', '£54.23'], ['The Requiem Red', '£22.65'], ['The Dirty Little Secrets of Getting Your Dream Job', '£33.34'], ['The Coming Woman: A Novel Based on the Life of the Infamous Feminist, Victoria Woodhull', '£17.93'], ['The Boys in the Boat: Nine Americans and Their Epic Quest for Gold at the 1936 Berlin Olympics', '£22.60'], ['The Black Maria', '£52.15'], ['Starving Hearts (Triangular Trade Trilogy, #1)', '£13.99'], ["Shakespeare's Sonnets", '£20.66'], ['Set Me Free', '£17.46'], ["Scott Pilgrim's Precious Little Life (Scott Pilgrim #1)", '£52.29'], ['Rip it Up and Start Again', '£35.02'], ['Our Band Could Be Your Life: Scenes from the American Indie Underground, 1981-1991', '£57.25'], ['Olio', '£23.88'], ['Mesaerion: The Best Science Fiction Stories 1800-1849', '£37.59'], ['Libertarianism for Beginners', '£51.33'], ["It's Only the Himalayas", '£45.17']]
>>> import panda as pd
Traceback (most recent call last):
  File "<python-input-15>", line 1, in <module>
    import panda as pd
ModuleNotFoundError: No module named 'panda'
>>> import pandas as pd
>>> df=pd.DataFrame({'Nom, Prix':tableau})
>>> writer =pd.ExcelWriter("pandas_table.xlsx", engine='xlsxwriter')
>>> df.to_excel(writer, sheet_name='Sheet1', startrow=1,header=False,index=False)
>>> workbook=writer.book
>>> worksheet= writer.sheets['Sheet1']
>>> (max_row,max_col)=df.shape
>>> column_settings=[] for header in df.columns: column_settings.append({'header': header})
  File "<python-input-23>", line 1
    column_settings=[] for header in df.columns: column_settings.append({'header': header})
                       ^^^
SyntaxError: invalid syntax
>>> column_settings=[]
>>> for header in df.columns: column_settings.append({'header': header})
...
>>> worksheet.add_table(0,0 ,max_row, max_col -1,{'columns':column_settings})
0
>>> df =pd.DataFrame(tableau[1:], columns=tableau[0])
>>> df.to_excel("livres.xlsx", index=False)
>>> df.to_excel("livres.xlsx", index=False)
... import os
... os.startfile("livres.xlsx")
...
>>> import os
... os.getcwd()
...
'C:\\Users\\eidan'
>>> import shutil
... os.makedirs("books-scraper", exist_ok=True)
... shutil.copy2("livres.xlsx", "books-scraper/livres.xlsx")
... os.chdir("books-scraper")
... os.getcwd()
...
'C:\\Users\\eidan\\books-scraper'
>>> import subprocess
... subprocess.run(["notepad", "scraper.py"])
...
exit()
