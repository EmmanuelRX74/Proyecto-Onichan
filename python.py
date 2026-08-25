import pandas as pd

df_medellin = pd.read_csv("sucursal_medellin.csv")
print(df_medellin.head(3))
print(df_medellin.columns)

df_bogota = pd.read_excel("sucursal_bogota.xlsx")
print(df_bogota.head(3))
print(df_bogota.columns)

df_barranquilla = pd.read_excel("sucursal_barranquilla.xlsx")
print(df_barranquilla.head(3))
print(df_barranquilla.columns)

df_cali = pd.read_csv("sucursal_cali.csv")
print(df_cali.head(3))
print(df_cali.columns)