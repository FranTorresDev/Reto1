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

# Organiza los datos en una colección de registros que conserve, como mínimo, la fecha y las temperaturas media, máxima y mínima.
fechas = datos['daily']['time']
temperaturas = {}

for fecha, temperaturaMinima, temperaturaMedia, temperaturaMaxima in zip(fechas, temperaturasMinimasCentigrados, temperaturasMediasCentigrados, temperaturasMaximasCentigrados):
    temperaturas[fecha]={
        "TemperaturaMinima": temperaturaMinima,
        "TemperaturaMedia": temperaturaMedia,
        "TemperaturaMaxima": temperaturaMaxima
    }

# Comprueba que puedes mostrar un registro completo, localizar el día con la media más alta y calcular la amplitud térmica diaria (máxima menos mínima).

# Mostrando registro completo

print(temperaturas)

# Mostrando el día con la media más alta:

mediaBuscar = -3000.0
fechaBuscar = ""
for fecha, temperatura in temperaturas.items():
    if float(temperatura["TemperaturaMedia"]) > mediaBuscar:
        mediaBuscar = float(temperatura["TemperaturaMedia"])
        fechaBuscar = fecha

print("Día con la media más alta: ", fechaBuscar, "Temperatura media de ese día ", mediaBuscar)

# Calculando la amplitud térmica:

for fecha, temperatura in temperaturas.items():
    temperatura["AmplitudTermica"] = float(temperatura["TemperaturaMaxima"]) - float(temperatura["TemperaturaMinima"])

print(temperaturas)