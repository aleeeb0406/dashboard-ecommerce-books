#  Dashboard de E-Commerce — Books to Scrape

## Descripción
Proyecto de análisis de datos end-to-end que incluye web scraping, 
limpieza de datos y visualización mediante un dashboard interactivo 
en Power BI. Se extrajeron y analizaron más de 1,000 productos del 
sitio Books to Scrape para identificar patrones de precios, 
disponibilidad y ratings.

## Tecnologías utilizadas
- Python (Web Scraping y limpieza de datos)
- BeautifulSoup4
- Pandas
- Power BI (Dashboard y visualizaciones)
- DAX (Medidas y KPIs)

## Flujo del proyecto
1. **Web Scraping** → Extracción de 1,000+ productos con Python
2. **Limpieza de datos** → Normalización, clasificación y exportación a CSV
3. **Visualización** → Dashboard interactivo en Power BI con DAX

## Análisis realizados
- Distribución de ratings (1 al 5)
- Relación entre precio y rating por categoría
- Disponibilidad de productos en stock
- Clasificación de productos por rango de precio 
  (Económico / Medio / Premium)

## KPIs del Dashboard
- Total de productos: 1,000
- Precio promedio: $35.07
- Rating promedio: 2.923

## Medidas DAX implementadas
- Total Productos
- Precio Promedio
- Rating Promedio
- Productos en Stock
- Productos por rango de precio (Económico, Medio, Premium)

## Estructura del proyecto
├── scraping.py            # Web scraping de Books to Scrape
├── limpieza.py            # Limpieza y transformación de datos
├── productos_limpios.csv  # Dataset limpio generado
└── dashboard.pdf          # Vista del dashboard en Power BI

## Fuente de datos
Sitio web: https://books.toscrape.com  
(Sitio creado específicamente para practicar web scraping)

## Cómo ejecutarlo
### 1. Instala las dependencias
pip install requests beautifulsoup4 pandas

### 2. Ejecuta el scraping
python scraping.py

### 3. Limpia los datos
python limpieza.py

### 4. Abre el dashboard
Importa productos_limpios.csv en Power BI Desktop
