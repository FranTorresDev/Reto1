import requests
import numpy as np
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
Dictemperaturas = {}

for fecha, temperaturaMinima, temperaturaMedia, temperaturaMaxima in zip(fechas, temperaturasMinimasCentigrados, temperaturasMediasCentigrados, temperaturasMaximasCentigrados):
    Dictemperaturas[fecha]={
        "TemperaturaMinima": temperaturaMinima,
        "TemperaturaMedia": temperaturaMedia,
        "TemperaturaMaxima": temperaturaMaxima
    }
    
'''
- Media aritmética: es el valor que obtenemos al sumar todas las temperaturas y dividir el resultado entre el número de temperaturas.
'''
sumaTemperaturasMinimas = 0.0
sumaTemperaturasMedias = 0.0
sumaTemperaturasMaximas = 0.0

for temperatura in temperaturasMinimasCentigrados:
    sumaTemperaturasMinimas += float(temperatura)

for temperatura in temperaturasMediasCentigrados:
    sumaTemperaturasMedias += float(temperatura)

for temperatura in temperaturasMaximasCentigrados:
    sumaTemperaturasMaximas += float(temperatura)
    
mediaTemperaturasMinimas = sumaTemperaturasMinimas / len(temperaturasMinimasCentigrados)
mediaTemperaturasMedias = sumaTemperaturasMedias / len(temperaturasMediasCentigrados)
mediaTemperaturasMaximas = sumaTemperaturasMaximas / len(temperaturasMaximasCentigrados)

print("La temperatura media de las temperaturas mínimas es: ", mediaTemperaturasMinimas, "ºC")
print("La temperatura media de las temperaturas medias es: ", mediaTemperaturasMedias, "ºC")
print("La temperatura media de las temperaturas máximas es: ", mediaTemperaturasMaximas, "ºC")

'''
- Mediana: es el valor que queda en el centro cuando ordenamos todas las temperaturas de menor a mayor 
(si tenemos un número impar de temperaturas, la mediana es el valor central, si tenemos un número par, la mediana es la media de los dos valores centrales)
'''
temperaturasMinimasOrdenadas = sorted(temperaturasMinimasCentigrados)
medianaTemperaturasMinimas = temperaturasMinimasOrdenadas[(len(temperaturasMinimasOrdenadas) // 2)]
print("Mediana de las temperaturas mínimas: ", medianaTemperaturasMinimas, "ºC")

temperaturasMediasOrdenadas = sorted(temperaturasMediasCentigrados)
medianaTemperaturasMedias = temperaturasMediasOrdenadas[(len(temperaturasMediasOrdenadas) // 2)]
print("Mediana de las temperaturas medias: ", medianaTemperaturasMedias, "ºC")

temperaturasMaximasOrdenadas = sorted(temperaturasMaximasCentigrados)
medianaTemperaturasMaximas = temperaturasMaximasOrdenadas[(len(temperaturasMaximasOrdenadas) // 2)]
print("Mediana de las temperaturas máximas: ", medianaTemperaturasMaximas, "ºC")

'''
- Valor máximo y mínimo: son, respectivamente, el mayor y el menor valor del conjunto.
'''

valorMinTaMin = min(temperaturasMinimasOrdenadas)
print("Valor mínimo de las temperaturas mínimas : ", valorMinTaMin, "ºC")
valorMaxTaMin = max(temperaturasMinimasOrdenadas)
print("Valor máximo de las temperaturas mínimas : ", valorMaxTaMin, "ºC")

valorMinTaMed = min(temperaturasMediasOrdenadas)
print("Valor mínimo de las temperaturas medias : ", valorMinTaMed, "ºC")
valorMaxTaMed = max(temperaturasMediasOrdenadas)
print("Valor máximo de las temperaturas medias : ", valorMaxTaMed, "ºC")

valorMinTaMax = min(temperaturasMaximasOrdenadas)
print("Valor mínimo de las temperaturas máximas : ", valorMinTaMax, "ºC")
valorMaxTaMax = max(temperaturasMaximasOrdenadas)
print("Valor máximo de las temperaturas máximas : ", valorMaxTaMax, "ºC")

'''
- Rango: es la diferencia entre el valor máximo y el valor mínimo.
'''
rangoTaMin = valorMaxTaMin - valorMinTaMin
print("Rango de las temperaturas mínimas:", rangoTaMin, "ºC")

rangoTaMed = valorMaxTaMed - valorMinTaMed
print("Rango de las temperaturas medias:", rangoTaMed, "ºC")

rangoTaMax = valorMaxTaMax - valorMinTaMax
print("Rango de las temperaturas máximas:", rangoTaMax, "ºC")
'''
- Varianza: es una medida que indica cuánto se alejan, en conjunto, los valores respecto a la media, para calcularla, 
se determina la diferencia entre cada temperatura y la media, se elevan esas diferencias al cuadrado y se calcula su promedio.
'''

varianzaTaMin = np.var(temperaturasMinimasCentigrados)
print("Varianza de las temperaturas mínimas: ", varianzaTaMin)

varianzaTaMed = np.var(temperaturasMediasCentigrados)
print("Varianza de las temperaturas medias: ", varianzaTaMed)

varianzaTaMax = np.var(temperaturasMaximasCentigrados)
print("Varianza de las temperaturas máximas: ", varianzaTaMax)

'''
- Desviación típica: es la raíz cuadrada de la varianza. Nos permite medir la dispersión de los valores. 
'''

desTipTaMin = np.std(temperaturasMinimasCentigrados)
print("Desviación típica de las temperaturas mínimas: ", desTipTaMin)

desTipTaMed = np.std(temperaturasMediasCentigrados)
print("Desviación típica de las temperaturas medias: ", desTipTaMed)

desTipTaMax = np.std(temperaturasMaximasCentigrados)
print("Desviación típica de las temperaturas máximas: ", desTipTaMax)