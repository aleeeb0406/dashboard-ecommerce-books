import pandas as pd

df = pd.read_csv("productos_raw.csv")

# Convertir rating de texto a número
rating_map = {
    'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5
}
df['rating_num'] = df['rating'].map(rating_map)

# Limpiar disponibilidad
df['en_stock'] = df['disponibilidad'].apply(
    lambda x: 'Sí' if 'In stock' in x else 'No'
)

# Clasificar precio
def clasificar_precio(precio):
    if precio < 20:
        return 'Económico'
    elif precio < 40:
        return 'Medio'
    else:
        return 'Premium'

df['rango_precio'] = df['precio'].apply(clasificar_precio)

# Eliminar duplicados y nulos
df = df.drop_duplicates()
df = df.dropna()

#print(df.dtypes)
#print(df.head())
#df.to_csv("productos_limpios.csv", index=False)
#print("✅ Archivo limpio guardado: productos_limpios.csv")

print(df)