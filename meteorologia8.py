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
numeroDeDias = len(fechas)

print("Número de días: ", numeroDeDias)
# 1. Muestra las temperaturas medias junto con sus fechas.

dicTaMedFecha = {}

for fecha, temperaturaMinima, temperaturaMedia, temperaturaMaxima in zip(fechas, temperaturasMinimasCentigrados, temperaturasMediasCentigrados, temperaturasMaximasCentigrados):
    dicTaMedFecha[fecha]= temperaturaMedia
    
print("Fecha y temperatura media: ", dicTaMedFecha)

# 2. Filtra la primera semana y la segunda quincena.

primeraSemana={}
segundaQuincena={}

for fecha, temperaturaMedia in dicTaMedFecha.items():
    dia = int(fecha[-2:])
    
    if dia >=1 and dia <=7:
        primeraSemana[fecha] = temperaturaMedia
    
    if dia >=16 and dia <=31:
        segundaQuincena[fecha] = temperaturaMedia

print("Primera semana: ", primeraSemana)
print("Segunda quincena: ", segundaQuincena)

# 3. Calcula las variaciones entre días consecutivos e identifica el mayor aumento y descenso.

variacionDia = 0.0

variaciones = {}

mayorAumento = -300.0
mayorDescenso = 300.0

for i in range(1, numeroDeDias):
    fecha = fechas[i]
    fechaAnterior = fechas[i-1]
    variacionDia = round(dicTaMedFecha[fecha] - dicTaMedFecha[fechaAnterior],2)
    variaciones[i] = variacionDia
    
    if variacionDia > mayorAumento:
        mayorAumento = variacionDia
        
    if variacionDia < mayorDescenso:
        mayorDescenso = variacionDia

print("Variaciones de las temperaturas", variaciones)

print("Mayor aumento de temperaturas: ", mayorAumento)
print("Mayor descenso de temperaturas: ", mayorDescenso)

# 4. Calcula una media móvil de tres días y compárala con los valores originales.

mediaMovil = {}
for i in range(2, numeroDeDias):
    fecha = fechas[i]
    suma = dicTaMedFecha[fechas[i-2]] + dicTaMedFecha[fechas[i-1]] + dicTaMedFecha[fecha]
    mediaMovil[i] = round(suma / 3, 2)

print("Media móvil: ", mediaMovil)

# 5. Divide el periodo en semanas y calcula la media de cada una.

semanas = {}

mediasSemanales = {}

for i in range(numeroDeDias):
    numeroSemana = i // 7 + 1
    
    if numeroSemana not in semanas:
        semanas[numeroSemana] = []
    
    semanas[numeroSemana].append(dicTaMedFecha[fechas[i]])
    
for numeroSemana in semanas:
    temperaturas = semanas[numeroSemana]
    suma = 0
    
    for temperatura in temperaturas:
        suma += temperatura
    
    mediasSemanales[numeroSemana] = round(suma / len(temperaturas), 2)
    
print("Medias semanales: ", mediasSemanales)