import requests
from bs4 import BeautifulSoup
import pandas as pd

productos = []
base_url = "https://books.toscrape.com/catalogue/"

for page in range(1, 51):  # 50 páginas = ~1000 productos
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    for book in soup.select('article.product_pod'):
        nombre = book.h3.a['title']
        precio = book.select_one('.price_color').text.strip()[2:]  
        disponibilidad = book.select_one('.availability').text.strip()
        rating_texto = book.p['class'][1]
        categoria_tag = soup.select_one('.breadcrumb li:nth-child(3) a')
        
        productos.append({
            'nombre': nombre,
            'precio': float(precio),
            'disponibilidad': disponibilidad,
            'rating': rating_texto,
        })

df = pd.DataFrame(productos)
print(f"Total productos: {len(df)}")
print(df.head())
df.to_csv("productos_raw.csv", index=False)
print(" Archivo guardado: productos_raw.csv")
