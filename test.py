import pandas as pd

#Creamos un Dataframe que es el objeto
#que almacena los Datos
df = pd.read_csv('data/got.csv')
#Imprimimos las 10 primeras filas del Dataframe
print(df.head(10))