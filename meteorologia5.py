import requests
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

# Ejercicio 1 Convierte las temperaturas a Fahrenheit.

temperaturasMediasFahrenheit = []
temperaturasMinimasFahrenheit = []
temperaturasMaximasFahrenheit = []

for temperatura in temperaturasMediasCentigrados:
    temperaturaConvertida = (9/5) * float(temperatura) +32
    temperaturasMediasFahrenheit.append(temperaturaConvertida)
    
for temperatura in temperaturasMinimasCentigrados:
    temperaturaConvertida = (9/5) * float(temperatura) +32
    temperaturasMinimasFahrenheit.append(temperaturaConvertida)
    
for temperatura in temperaturasMaximasCentigrados:
    temperaturaConvertida = (9/5) * float(temperatura) +32
    temperaturasMaximasFahrenheit.append(temperaturaConvertida)
    
print("Temperaturas medias convertidas a Fahrenheit ", temperaturasMediasFahrenheit, "\n")
print("Temperaturas mínimas convertidas a Fahrenheit ", temperaturasMinimasFahrenheit, "\n")
print("Temperaturas máximas convertidas a Fahrenheit ", temperaturasMaximasFahrenheit, "\n")

# Ejercicio 2 Crea listas con temperaturas en dos rangos, un rango con las temperaturas menor o igual a la media y otra como superior a la media, usa las temperaturas en ºC.

mediaTemperaturasMediasCentigrados = 0.0
mediaTemperaturasMinimasCentigrados = 0.0
mediaTemperaturasMaximasCentigrados = 0.0

cantidadDias = 0

if len(temperaturasMediasCentigrados) == len(temperaturasMinimasCentigrados) and len(temperaturasMaximasCentigrados) == len(temperaturasMediasCentigrados):
    cantidadDias = len(temperaturasMediasCentigrados)

for temperatura in temperaturasMediasCentigrados:
    mediaTemperaturasMediasCentigrados +=float(temperatura)

mediaTemperaturasMediasCentigrados = mediaTemperaturasMediasCentigrados/cantidadDias

for temperatura in temperaturasMinimasCentigrados:
    mediaTemperaturasMinimasCentigrados +=float(temperatura)

mediaTemperaturasMinimasCentigrados = mediaTemperaturasMinimasCentigrados/cantidadDias

for temperatura in temperaturasMaximasCentigrados:
    mediaTemperaturasMaximasCentigrados +=float(temperatura)

mediaTemperaturasMaximasCentigrados = mediaTemperaturasMaximasCentigrados/cantidadDias

mediaTotal = (mediaTemperaturasMediasCentigrados + mediaTemperaturasMinimasCentigrados + mediaTemperaturasMaximasCentigrados) / 3

temperaturasSuperiorMedia = []
temperaturasInferiorMedia = []

for temperatura in temperaturasMediasCentigrados:
    if temperatura <= mediaTotal:
        temperaturasInferiorMedia.append(temperatura)
    else:
        temperaturasSuperiorMedia.append(temperatura)
        
for temperatura in temperaturasMinimasCentigrados:
    if temperatura <= mediaTotal:
        temperaturasInferiorMedia.append(temperatura)
    else:
        temperaturasSuperiorMedia.append(temperatura)
        
for temperatura in temperaturasMaximasCentigrados:
    if temperatura <= mediaTotal:
        temperaturasInferiorMedia.append(temperatura)
    else:
        temperaturasSuperiorMedia.append(temperatura)

print("Temperatura media: ", mediaTotal)
print("Temperaturas superiores a la media: ", temperaturasSuperiorMedia, "\n")
print("Temperaturas inferiores a la media: ", temperaturasInferiorMedia, "\n")

# Ejercicio 3 Clasifica cada temperatura como inferior, igual o superior a 15 °C.

temperaturas = {}
mensajeSuperior = "Es superior a 15ºC"
mensajeInferior = "Es inferior a 15ºC"

for temperatura in temperaturasMediasCentigrados:
    if temperatura <= 15:
        temperaturas[temperatura]=mensajeInferior
    else:
        temperaturas[temperatura]=mensajeSuperior
        
for temperatura in temperaturasMinimasCentigrados:
    if temperatura <= 15:
        temperaturas[temperatura]=mensajeInferior
    else:
        temperaturas[temperatura]=mensajeSuperior
        
for temperatura in temperaturasMaximasCentigrados:
    if temperatura <= 15:
        temperaturas[temperatura]=mensajeInferior
    else:
        temperaturas[temperatura]=mensajeSuperior
        
print("\n",temperaturas)

# 4. Crea una lista con los índices de los días cuya temperatura media superó los 15 °C.

listaIndicesTMSup15 = []

print("\n Temperaturas Medias Centígrados: ", temperaturasMediasCentigrados)

for temperatura in temperaturasMediasCentigrados:
    if temperatura > 15:
        listaIndicesTMSup15.append(temperatura)

print("\n Lista con los índices de temperaturas medias dónde se superaron los 15ºC: ", listaIndicesTMSup15)

# 5. Construye tuplas con cada temperatura en Celsius y su equivalente en Fahrenheit.

temperaturasMinimasCentigradosFahrenheit = list(zip(temperaturasMinimasCentigrados, temperaturasMinimasFahrenheit))
print ("\n Tupla de mínimas: ", temperaturasMinimasCentigradosFahrenheit)

temperaturasMediasCentigradosFahrenheit = list(zip(temperaturasMediasCentigrados, temperaturasMediasFahrenheit))
print ("\n Tupla de medias: ", temperaturasMediasCentigradosFahrenheit)

temperaturasMaximasCentigradosFahrenheit = list(zip(temperaturasMaximasCentigrados, temperaturasMaximasFahrenheit))
print ("\n Tupla de máximas: ", temperaturasMaximasCentigradosFahrenheit)

# 6. Calcula la variación respecto al día anterior.

variacionMinima = 0.0
variacionMedia = 0.0
variacionMaxima = 0.0

listaVariacionesMinimas = []
listaVariacionesMedias = []
listaVariacionesMaximas = []

for i in range(len(temperaturasMinimasCentigrados)):
    variacionMinima = temperaturasMinimasCentigrados[i] - temperaturasMinimasCentigrados[i-1]
    listaVariacionesMinimas.append(variacionMinima)
    
print("\n Variaciones de las mínimas con respecto al día anterior: ", listaVariacionesMinimas)

for i in range(len(temperaturasMediasCentigrados)):
    variacionMedia = temperaturasMediasCentigrados[i] - temperaturasMediasCentigrados[i-1]
    listaVariacionesMedias.append(variacionMedia)
    
print("\n Variaciones de las medias con respecto al día anterior: ", listaVariacionesMedias)

for i in range(len(temperaturasMaximasCentigrados)):
    variacionMaxima = temperaturasMaximasCentigrados[i] - temperaturasMaximasCentigrados[i-1]
    listaVariacionesMaximas.append(variacionMaxima)
    
print("\n Variaciones de las maximas con respecto al día anterior: ", listaVariacionesMaximas)

# 6. Calcula la variación respecto al día anterior.