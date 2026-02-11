import pandas as pd
import matplotlib.pyplot as plt

# ANALISIS DE UN CASO REAL 

# 1. Leer y obtener los datos para el analisis 

barco = pd.read_csv( "c:/Users/user/Documents/clase 11/titanic.csv")

print(barco.head(10))
print(barco.info())

#2. Limpieza de datos

#verificar si hay valores nulos
print(barco.isnull().sum())

#eliminar los valores
barco = barco.dropna().reset_index(drop=True)

#verificar si hay duplicados
print(barco.duplicated().sum())

#eliminar los duplicados
barco=barco.drop_duplicates()

#conversión de datos    

barco["Age"] = barco["Age"].astype(int)

#crear nuevas columnas

barco["Tamaño familia"] = barco["SibSp"] + barco["Parch"]

#Ordenar datos

barco_sort = barco.sort_values(by="Age").reset_index(drop=True)

print(barco_sort)

# 3. Resultados

#Aplicar estadistica

print(barco["Age"].mean())

print(barco["Fare"].max())

#visualizacion de datos

barco["Age"].hist(bins=30)
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()

#creación de resumen de datos
resumen = barco.describe()

#exportacion de los resultados
resumen.to_csv("Resumen.csv", encoding="utf-8", index=False)


def categorize_age(age):
    if age < 18:
        return "Niño"
    elif age < 60:
        return "Adulto"
    else:
        return "Anciano"
    
barco["Categoria Edad"] = barco["Age"].apply(categorize_age)
print(barco)

sobrevivientes_barco = barco[barco["Survived"] == 1].reset_index(drop=True)
print(sobrevivientes_barco)

mean_age_by_class = barco.groupby("Pclass")["Age"].mean()
print(mean_age_by_class)

pivot_table = barco.pivot_table(index="Sex", columns="Pclass", values="Fare", aggfunc="mean")
print(pivot_table)
