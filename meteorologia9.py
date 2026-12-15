'''
Crea gráficos para mostrar la evolución de las temperaturas medias, máximas y mínimas; compara también
las semanas y representa las amplitudes térmicas. Añade títulos, etiquetas y leyendas. Guarda los gráficos en
formato PNG.
Se crearan los siguientes gráficos:

Gráfico de líneas: evolución de las temperaturas: el gráfico de líneas es una buena primera opción
cuando queremos observar cómo cambian las temperaturas a lo largo del tiempo. Indica título y
leyendas. Cada línea de distinto color.

Gráfico de barras: comparar temperaturas. Un gráfico de barras permite comparar valores concretos
entre categorías, podemos comparar los valores semanales, tanto de la temperatura media, máxima y
mínima, usando los datos del apartado 8.

Histograma: distribución de las temperaturas. El histograma permite estudiar cómo se distribuyen los
valores. En lugar de centrarnos en qué día se registró una temperatura, observamos qué intervalos de
temperatura son más frecuentes. 

Representar mediante un histograma la distribución de las temperaturas medias. Identificar el
intervalo de temperaturas que contiene más días.
Determinar si las temperaturas están concentradas en torno a un valor o están muy dispersas.
Repetir el histograma para las temperaturas máximas y mínimas.
Comparar los tres histogramas y explicar las diferencias.

Diagrama de dispersión: relación entre temperaturas máximas y mínimas. Intenta obtener conclusiones
de la posible relación entre ambas variables. ¿Se podría predecir la temperatura máxima de un día
conocida la temperatura mínima?

Al terminar, explica qué gráfico te ayuda más a estudiar la evolución temporal y redacta tres conclusiones
basadas en tus representaciones.

'''

import requests
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime 

url = "https://archive-api.open-meteo.com/v1/archive"
parametros = {
"latitude": 37.7796,
"longitude": -3.7849,
"start_date": "2025-01-01",
"end_date": "2025-01-31",
"daily": "temperature_2m_mean,temperature_2m_max,temperature_2m_min",
"timezone": "Europe/Madrid",
}
respuesta = requests.get(url, params=parametros, timeout=30)
respuesta.raise_for_status()
datos = respuesta.json()

temperaturasMediasCentigrados = datos['daily']["temperature_2m_mean"]
temperaturasMinimasCentigrados = datos['daily']["temperature_2m_min"]
temperaturasMaximasCentigrados = datos['daily']["temperature_2m_max"]
fechas = datos['daily']['time']
numDias = len(fechas)

# Gráfico de líneas:

fechasConvertidas = []
for fecha in fechas:
    fechasConvertidas.append(datetime.strptime(fecha, "%Y-%m-%d"))


plt.title("Temperaturas durante el mes")

plt.plot(fechasConvertidas, temperaturasMinimasCentigrados, color="blue", marker="o", label="Temperaturas Mínimas")
plt.plot(fechasConvertidas, temperaturasMediasCentigrados, color="orange",marker="o", label="Temperaturas Medias")
plt.plot(fechasConvertidas, temperaturasMaximasCentigrados, color="red",marker="o", label="Temperaturas Máximas")

plt.xticks(fechas,rotation=90)
plt.legend()
plt.grid()
plt.show()

# Gráfico de barras:

x = np.arange(numDias)
ancho = 0.25
plt.title("Temperaturas durante el mes")

plt.bar(x - ancho , temperaturasMinimasCentigrados, ancho,color="blue", label="Temperaturas Mínimas")
plt.bar(x, temperaturasMediasCentigrados, ancho,color="orange", label="Temperaturas Medias")
plt.bar(x + ancho, temperaturasMaximasCentigrados, ancho, color="red", label="Temperaturas Máximas")

plt.xticks(x, fechas,rotation=90)

plt.legend()
plt.grid()
plt.show()

# Histograma:

plt.hist(temperaturasMinimasCentigrados, color = "blue", edgecolor="black", label="Temperaturas mínimas")
plt.title("Histograma de temperaturas mínimas")

plt.xticks(fechasConvertidas,rotation=90)
plt.ylabel("Temperaturas")

plt.show()

plt.hist(temperaturasMediasCentigrados, color = "orange", edgecolor="black", label="Temperaturas medias")
plt.title("Histograma de temperaturas medias")

plt.xticks(fechasConvertidas,rotation=90)
plt.ylabel("Temperaturas")

plt.show()

plt.hist(temperaturasMaximasCentigrados, color = "red", edgecolor="black", label="Temperaturas máximas")
plt.title("Histograma de temperaturas máximas")

plt.xticks(fechasConvertidas ,rotation=90)
plt.ylabel("Temperaturas")

plt.legend()
plt.show()

# Diagrama de dispersión:

plt.scatter(fechasConvertidas, temperaturasMinimasCentigrados, color="blue", label="Temperaturas mínimas")
plt.scatter(fechasConvertidas, temperaturasMaximasCentigrados, color="red", label="Temperaturas máximas")

plt.xticks(fechasConvertidas,rotation=90)
plt.ylabel("Temperaturas")

plt.grid()
plt.legend()
plt.show()