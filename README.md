# Preguntas de comprension:
## Pregunta 1: ¿Qué hace glob.glob()?

**glob.glob() sirve para buscar archivos que coincidan con un patrón determinado.**

*En el código:*

archivos_csv = glob.glob("data/sucursal_*.csv")

*Busca dentro de la carpeta data todos los archivos que comiencen con sucursal_ y terminen en .csv.*

*Por ejemplo, podría encontrar:*

*sucursal_1.csv*
*sucursal_2.csv*
*sucursal_3.csv*

**El símbolo * significa "cualquier texto".**

*Lo mismo ocurre con:*

archivos_xlsx = glob.glob("data/sucursal_*.xlsx")

*que busca los archivos Excel que tengan ese mismo patrón.*

**En resumen: glob.glob() permite encontrar automáticamente varios archivos sin tener que escribir el nombre de cada uno manualmente.**

## Pregunta 2: ¿Qué hace pd.concat()? ¿Por qué se ejecuta dos veces?

**pd.concat() sirve para unir varios DataFrames en uno solo.**

*En este código:*

**df_consolidado = pd.concat(lista_informes, ignore_index=True)**

*se juntan todos los archivos CSV y Excel que fueron leídos anteriormente.*

*Por ejemplo, si tenemos:*

*Sucursal 1 → 10 registros*
*Sucursal 2 → 15 registros*
*Sucursal 3 → 20 registros*

**pd.concat() los convierte en un solo DataFrame con 45 registros.**

**¿Por qué se usa dos veces?**

*La primera vez:*

**df_consolidado = pd.concat(lista_informes, ignore_index=True)**

*se hace una primera unión de los datos. Después, el programa renombra las columnas:*

**lista_informes[i] = df.rename(columns={...})**

*Como los DataFrames originales fueron modificados, se vuelve a utilizar:*

**df_consolidado = pd.concat(lista_informes, ignore_index=True)**

*para crear nuevamente el consolidado, pero esta vez con los nombres de columnas corregidos.*

**En resumen: se utiliza dos veces porque primero se unen los datos y después se vuelven a unir teniendo en cuenta los cambios realizados en las columnas.**

## Pregunta 3: ¿Qué hace enumerate()? ¿Por qué se necesita aquí i?

**enumerate() permite recorrer una lista obteniendo la posición y el elemento al mismo tiempo.**

*En este caso:*

*for i, df in enumerate(lista_informes):*
*i → indica la posición del elemento dentro de la lista.*
*df → contiene el DataFrame que se está recorriendo.*

*Por ejemplo:*

*i = 0 → primer DataFrame*
*i = 1 → segundo DataFrame*
*i = 2 → tercer DataFrame*

**Se necesita i porque después se utiliza para reemplazar el DataFrame original dentro de la lista:**

**lista_informes[i] = df.rename(columns={...})**

*Esto significa que se toma el DataFrame que está en esa posición y se guarda nuevamente en la misma posición, pero con las columnas renombradas.*

**En resumen: enumerate() permite saber qué posición ocupa cada DataFrame para poder modificarlo directamente dentro de lista_informes.**

## Pregunta 4: ¿Qué hace drop_duplicates()? ¿Qué hace fillna()?

**drop_duplicates() Sirve para eliminar registros repetidos.**

*En el código:*

**df_consolidado = df_consolidado.drop_duplicates()**

*Si existen dos filas exactamente iguales, drop_duplicates() elimina una de ellas y deja solamente una.*

*Por ejemplo:*
```
|Juan  | Camisa   | 50000|
|------------------------| 
|Juan  | Camisa   | 50000|
|------------------------| 
|Pedro | Pantalón | 70000|
```

*Después de utilizar drop_duplicates():*
```
|Juan  | Camisa   | 50000|
|------------------------|
|Pedro | Pantalón | 70000|
```

*Esto ayuda a evitar que una misma venta se cuente dos veces.*

**fillna() sirve para reemplazar los valores vacíos o faltantes.**

*Por ejemplo:*

**df_consolidado['metodo_pago'] = df_consolidado['metodo_pago'].fillna("No especificado")**

*Si una venta no tiene método de pago, se coloca:*

*No especificado*

*También se utiliza aquí:*

**df_consolidado['precio_unitario'] = df_consolidado['precio_unitario'].fillna(promedio_precio)**

*En este caso, los precios que estén vacíos se reemplazan por el precio promedio calculado anteriormente.*

**En resumen: drop_duplicates() → elimina datos repetidos. fillna() → completa datos que están vacíos.**

## Pregunta 5: ¿Qué hace groupby()? ¿Cuál es la diferencia entre el gráfico de barras y el de torta y cuándo usar cada uno?

**groupby() sirve para agrupar los datos según una columna y después realizar operaciones sobre cada grupo.**

*En el código:*

**ventas_categoria = df_consolidado.groupby('categoria')['precio_unitario'].sum()**

*se agrupan las ventas según su categoría y se suman los precios de cada categoría.*

*Por ejemplo:*

*Ropa       → $500.000*

*Suplementos → $800.000*

*Accesorios → $300.000*

*Después se utiliza un gráfico de barras para mostrar esos resultados.*

*Gráfico de barras*

**ventas_categoria.plot(kind='bar')**

*Utiliza barras para comparar cantidades o valores entre diferentes categorías.*

*Es recomendable cuando queremos comparar fácilmente varios grupos.*

*Por ejemplo:*

*Ropa          █████*

*Suplementos   ████████*

*Accesorios    ███*

*Gráfico de torta*

**ventas_vendedor.plot(kind='pie')**

*El gráfico de torta divide un círculo en partes para mostrar qué porcentaje representa cada grupo del total.*

*En este código se utiliza para mostrar la participación de cada vendedor.*

*Por ejemplo:*

*Vendedor A → 40%*

*Vendedor B → 35%*

*Vendedor C → 25%*

*Diferencia principal*

*Gráfico	¿Para qué sirve?*

**Barras:	Comparar valores entre diferentes categorías**

**Torta:	Mostrar qué porcentaje representa cada parte del total**

**En resumen: usaría el gráfico de barras cuando quiero comparar categorías y el gráfico de torta cuando quiero mostrar la participación porcentual de cada elemento en un total.**


