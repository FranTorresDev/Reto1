
# Reto temperaturas hecho por Francisco Javier Torres Almagro.

## 1. Explora la API.

**Antes de programar, observa la información que proporciona Open-Meteo. Abre la consulta de temperaturas históricas de Jaén y examina la respuesta.**

[Histórico de temperaturas en Jaen](https://archive-api.open-meteo.com/v1/archive?latitude=37.7796&longitude=-3.7849&start_date=2025-01-01&end_date=2025-01-31&daily=temperature_2m_mean,temperature_2m_max,temperature_2m_min&timezone=Europe%2FMadrid)  

Responde:

**1. ¿Qué información proporciona el servicio?**
Muestra las temperaturas para una estación meteorológica situada a las afueras de la ciudad de Jaén durante el mes de enero de 2025.
**2. ¿Qué significan latitude y longitude?**
Son las coordenadas geográficas, concretamente situan la estación a las afueras de Jaén.
**3. ¿Qué fechas se están consultando?**
Todo el mes de enero de 2025.
**4. ¿Qué información solicitan temperature_2m_mean , temperature_2m_max y temperature_2m_min?**
La temperatura media, la máxima, y la mínima.
**5. ¿En qué formato se presenta la respuesta?**
En formato JSON.
**6. ¿Qué diferencias observas entre esa respuesta y una lista de Python?**
Ninguna, tiene la misma estructura.
**7. ¿Qué ocurriría si cambiásemos end_date para consultar hasta el 15 de enero?**
Que habría menos datos de temperaturas disponibles.
**8. ¿Qué ventaja tiene consultar una API frente a introducir los datos manualmente?**
Eficiencia y velocidad, aunque también la posibilidad de automatizar procesos.
## 2. Realiza una petición desde Python.

La biblioteca requests permite realizar peticiones HTTP. Instálala desde la terminal:
```bash
python -m pip install requests
```
Crea un archivo llamado meteorologia.py y escribe este programa:
```python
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
print(datos)
```

Ejecuta el programa y observa el resultado. requests.get() envía la petición; raise_for_status() informa de errores HTTP y respuesta.json() convierte la respuesta JSON en objetos de Python. No tienes que importar json : viene incluido en Python. 
Comprueba tu comprensión:

**1. ¿Para qué sirve import requests?**
Para poder realizar la petición a la url.
**2. ¿Qué tipo de objeto es parametros?**
Un diccionario.
**3. ¿Qué diferencia hay entre url y parametros?**
Url es la parte estática y parámetros son la búsqueda dentro de la misma.
**4. ¿Qué hacen timeout=30 y raise_for_status()?**
Timeout=30 establece el tiempo límite a 30 milisegundos.
raise_for_status() sirve para saber si la conexión a la url ha sido exitosa o no dependiendo del estado que devuelva. 
**5. ¿Qué diferencia hay entre respuesta y datos?**
Respuesta está en texto plano, datos está formateado a json.
**6. ¿Qué podría ocurrir si falla la conexión o el servidor devuelve un error**
Que no habría ninguna respuesta.
**7. ¿Por qué separamos los parámetros de la dirección URL?**
Para poder modificarlos a nuestro antojo para poder cambiar los datos recibidos según nuestras necesidades.
**8. ¿En qué se diferencia una petición GET de una petición POST?**
Una petición GET obtiene los datos o respuesta de la url.
Una petición POST manda datos a una url

## 3. Explora la estructura de los datos.

Examina el diccionario datos . Puedes empezar mostrando sus claves:

```python
print(datos.keys())
```

**1. ¿Qué valores tienen las claves latitude y longitude ?**
Latitude: 37.785587, longitude: -3.7349243
**2. ¿Qué claves contiene diarios ?**
Las fechas
**3. ¿Qué unidades se utilizan para la temperatura?**
Grados celsius.
**4. ¿Qué tipos de dato devuelven type(datos['daily']) , type(datos['daily']['time']) y type(datos['daily']["temperature_2m_mean"])?**
```python
type(datos['daily'])=Diccionario.
type(datos['daily']['time'])=Lista.
type(datos['daily']["temperature_2m_mean"])=Lista.
```
**5. ¿Cuántas fechas y temperaturas has obtenido?**
31 fechas y 31 temperaturas.
**6. Comprueba que las listas de fechas, temperaturas medias, máximas y mínimas tienen la misma longitud. ¿Por qué deben coincidir?**
Porque si no habría algún dato no registrado o perdido.
**7. Muestra la primera fecha, la temperatura media del primer día y la máxima del último.**
Primera fecha:

```python
print("Primera fecha:", datos['daily']['time'][0])
Primera fecha: 2025-01-01
```
Temperatura media del primer día:
```python
print("Temperatura media del primer día:", datos['daily']["temperature_2m_mean"][0])
Temperatura media del primer día: 7.1
```
Temperatura máxima del último día:

```python
print("Temperatura máxima del último día:", datos['daily']["temperature_2m_max"][-1])
Temperatura máxima del último día: 10.5

```
**8. ¿Qué sucede si intentas acceder a una posición que no existe?**
Da un error:

```python
    print("Temperatura máxima del último día:", datos['daily']["temperature_2m_max"][-50])
                                                ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^
IndexError: list index out of range
```
**9. ¿Cómo comprobarías si una clave está presente antes de utilizarla?**

```python
if "temperatura" in datos.keys():
    print("Está en las claves")
else:
    print("No está en las claves")
```

## 4. Calcula estadísticas con las temperaturas.

Guarda la lista de temperaturas medias en una variable:

```python
temperaturas = datos['daily']["temperature_2m_mean"]
print(temperaturas)
```

Practica con esta lista. Calcula la suma, la media, el valor máximo y el mínimo. Después responde:

**1. ¿Cuáles son las cinco primeras y las cinco últimas temperaturas?**
```python
print("Cinco primeras temperaturas: ", temperaturas[:5])
```
Cinco primeras temperaturas:  [7.1, 7.3, 7.4, 8.1, 9.5]
```python
print("Cinco últimas temperaturas: ", temperaturas[-5:])
```
Cinco últimas temperaturas:  [14.8, 9.1, 8.1, 7.4, 6.6]

**2. ¿Cuántos valores contiene la lista?**
```python
print("Número de valores de la lista: ", len(temperaturas))
```
Número de valores de la lista:  31

**3. ¿Cuál es la diferencia entre la temperatura más alta y la más baja?**
```python
temperaturaMasAlta = max(temperaturasMaximas)
print("La temperatura más alta es: ", temperaturaMasAlta)

temperaturaMasBaja = min(temperaturasMinimas)
print("La temperatura más baja es: ", temperaturaMasBaja)

print("Diferencia entre la temperatura más baja y la más alta: ", temperaturaMasAlta-temperaturaMasBaja)
```
La temperatura más alta es:  18.6
La temperatura más baja es:  -1.1
Diferencia entre la temperatura más baja y la más alta:  19.700000000000003

**4. ¿Cuántos días superaron los 15 °C? ¿Cuántos estuvieron por debajo de 10 °C?**
**5. Crea una lista con las temperaturas superiores a 15 °C y otra con temperaturas inferiores a 10 °C.**
```python
numDiasTempMayor15 = 0
numDiasTempMenor10 = 0

temperaturasMayor15=[]
temperaturasMenor10=[]

for temperatura in temperaturasMinimas:
    if temperatura>15:
        numDiasTempMayor15+=1
        temperaturasMayor15.append(temperatura)
    if temperatura<10:
        numDiasTempMenor10+=1
        temperaturasMenor10.append(temperatura)

for temperatura in temperaturasMaximas:
    if temperatura>15:
        numDiasTempMayor15+=1
        temperaturasMayor15.append(temperatura)
    if temperatura<10:
        numDiasTempMenor10+=1
        temperaturasMenor10.append(temperatura)

for temperatura in temperaturasMedias:
    if temperatura>15:
        numDiasTempMayor15+=1
        temperaturasMayor15.append(temperatura)
    if temperatura<10:
        numDiasTempMenor10+=1
        temperaturasMenor10.append(temperatura)

print("Número de días con temperatura mayor a 15ºC:", numDiasTempMayor15)
print("Número de días con temperatura menor a 10ºC:", numDiasTempMenor10)

print("Temperaturas superiores a 15ºC:", temperaturasMayor15)
print("Temperaturas inferiores a 10ºC:", temperaturasMenor10)
```
Número de días con temperatura mayor a 15ºC: 9
Número de días con temperatura menor a 10ºC: 49
Temperaturas superiores a 15ºC: [15.8, 15.2, 15.7, 17.5, 18.6, 17.1, 16.0, 17.5, 16.8]
Temperaturas inferiores a 10ºC: [2.4, 2.5, 3.0, 3.9, 3.5, 7.4, 3.1, 3.7, 9.2, 7.0, 9.5, 7.1, 0.9, -1.1, 0.0, 2.5, 0.0, 2.2, 1.9, 2.4, 9.1, 9.4, 5.8, 6.1, 4.1, 6.8, 3.2, 5.2, 3.5, 9.1, 7.1, 7.3, 7.4, 8.1, 9.5, 7.1, 8.3, 6.0, 4.3, 5.2, 5.2, 5.1, 6.0, 6.3, 7.5, 9.1, 8.1, 7.4, 6.6]

**6. Comprueba si todas las temperaturas son superiores a 0 °C y si alguna supera los 20 °C.**

```python
boolTemperaturasMinInf0 = all(temperatura<0 for temperatura in temperaturasMinimas)
boolTemperaturasMaxInf0 = all(temperatura<0 for temperatura in temperaturasMaximas)
boolTemperaturasMedInf0 = all(temperatura<0 for temperatura in temperaturasMedias)

boolTemperaturasInf0 = boolTemperaturasMinInf0 and boolTemperaturasMaxInf0 and boolTemperaturasMedInf0

if boolTemperaturasInf0==False:
    print("Hay temperaturas inferiores a 0ºC")
else:
    print("No hay temperaturas inferiores a 0ºC")
```
Hay temperaturas inferiores a 0º

```python
boolTemperaturasMinMas20 = any(temperatura>20 for temperatura in temperaturasMinimas)
boolTemperaturasMaxMas20 = any(temperatura>20 for temperatura in temperaturasMaximas)
boolTemperaturasMedMas20 = any(temperatura>20 for temperatura in temperaturasMedias)

boolTemperaturasMas20 = boolTemperaturasMinMas20 and boolTemperaturasMaxMas20 and boolTemperaturasMedMas20

if boolTemperaturasMas20==False:
    print("No hay temperaturas superiores a 20ºC")
else:
    print("Hay temperaturas superiores a 20ºC")
```
No hay temperaturas superiores a 20ºC

**7. Redondea los valores a un decimal y guarda el resultado en otra lista.**

**8. Ordena las temperaturas de menor a mayor sin alterar la lista original.**
```python
listaOrdenadaTempMin = sorted(temperaturasMinimas)
listaOrdenadaTempMed = sorted(temperaturasMedias)
listaOrdenadaTempMax = sorted(temperaturasMaximas)

print("Temperaturas mínimas ordenadas: ", listaOrdenadaTempMin)
print("Temperaturas medias ordenadas: ", listaOrdenadaTempMed)
print("Temperaturas máximas ordenadas: ", listaOrdenadaTempMax)
```
Temperaturas mínimas ordenadas:  [-1.1, 0.0, 0.0, 0.9, 1.9, 2.2, 2.4, 2.4, 2.5, 2.5, 3.0, 3.1, 3.2, 3.5, 3.5, 3.7, 3.9, 4.1, 5.2, 5.8, 6.1, 6.8, 7.0, 7.1, 7.4, 9.1, 9.2, 9.4, 9.5, 10.2, 10.3]
Temperaturas medias ordenadas:  [4.3, 5.1, 5.2, 5.2, 6.0, 6.0, 6.3, 6.6, 7.1, 7.1, 7.3, 7.4, 7.4, 7.5, 8.1, 8.1, 8.3, 9.1, 9.5, 10.2, 10.2, 10.3, 10.4, 10.6, 11.3, 12.0, 12.3, 12.6, 12.8, 14.4, 14.8]
Temperaturas máximas ordenadas:  [9.1, 10.5, 10.5, 10.7, 10.8, 10.9, 11.0, 11.1, 11.1, 11.2, 11.4, 11.9, 12.0, 12.6, 12.8, 12.9, 12.9, 13.0, 13.5, 14.1, 14.6, 14.8, 15.2, 15.7, 15.8, 16.0, 16.8, 17.1, 17.5, 17.5, 18.6]

**9. Calcula la diferencia entre cada temperatura y la media del periodo. Nos interesa los valores absolutos.**


Recuerda: la temperatura media de un día no es lo mismo que su temperatura máxima.







## 5. Transforma y filtra datos

Utiliza comprensiones de listas para crear nuevas colecciones. La conversión de grados Celsius a Fahrenheit es:
    F = (9/5)C+32

Realiza estas actividades:
1. Convierte las temperaturas a Fahrenheit.

```python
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
```

2. Crea listas con temperaturas en dos rangos, un rango con las temperaturas menor o igual a la media y
otra como superior a la media, usa las temperaturas en ºC.

```python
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
```


3. Clasifica cada temperatura como inferior, igual o superior a 15 °C.

```python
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
```


4. Crea una lista con los índices de los días cuya temperatura media superó los 15 °C.

```python
listaIndicesTMSup15 = []

print("\n Temperaturas Medias Centígrados: ", temperaturasMediasCentigrados)

for temperatura in temperaturasMediasCentigrados:
    if temperatura > 15:
        listaIndicesTMSup15.append(temperatura)

print("\n Lista con los índices de temperaturas medias dónde se superaron los 15ºC: ", listaIndicesTMSup15)
```

5. Construye tuplas con cada temperatura en Celsius y su equivalente en Fahrenheit.

```python
temperaturasMinimasCentigradosFahrenheit = list(zip(temperaturasMinimasCentigrados, temperaturasMinimasFahrenheit))
print ("\n Tupla de mínimas: ", temperaturasMinimasCentigradosFahrenheit)

temperaturasMediasCentigradosFahrenheit = list(zip(temperaturasMediasCentigrados, temperaturasMediasFahrenheit))
print ("\n Tupla de medias: ", temperaturasMediasCentigradosFahrenheit)

temperaturasMaximasCentigradosFahrenheit = list(zip(temperaturasMaximasCentigrados, temperaturasMaximasFahrenheit))
print ("\n Tupla de máximas: ", temperaturasMaximasCentigradosFahrenheit)
```

6. Calcula la variación respecto al día anterior.

```python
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

 Variaciones de las mínimas con respecto al día anterior:  [-1.1, 0.10000000000000009, 0.5, 0.8999999999999999, -0.3999999999999999, 3.9000000000000004, -4.300000000000001, 0.6000000000000001, 5.499999999999999, -2.1999999999999993, 2.5, -2.4000000000000004, -6.199999999999999, -2.0, 1.1, 2.5, -2.5, 2.2, -0.30000000000000027, 0.5, 6.699999999999999, 1.0999999999999996, -0.7999999999999989, -3.6000000000000005, 0.2999999999999998, -2.0, 6.200000000000001, -3.500000000000001, -3.5999999999999996, 2.0, -1.7000000000000002]

 Variaciones de las medias con respecto al día anterior:  [0.5, 0.20000000000000018, 0.10000000000000053, 0.6999999999999993, 1.4000000000000004, 0.6999999999999993, -3.0999999999999996, 1.200000000000001, 4.0, -2.0, 1.6999999999999993, -1.4000000000000004, -4.6, -1.7000000000000002, 0.9000000000000004, 0.0, -0.10000000000000053, 0.9000000000000004, 0.2999999999999998, 1.2000000000000002, 5.300000000000001, 1.5999999999999996, -1.8000000000000007, -2.1999999999999993, -0.20000000000000107, 1.1000000000000014, 3.5, -5.700000000000001, -1.0, -0.6999999999999993, -0.8000000000000007]

 Variaciones de las maximas con respecto al día anterior:  [2.3000000000000007, 0.09999999999999964, 0.0, -0.3000000000000007, 3.200000000000001, -3.8000000000000007, -1.1999999999999993, 4.399999999999999, 0.5, -1.0999999999999996, 0.20000000000000107, -0.7000000000000011, -3.0999999999999996, -0.3000000000000007, 0.20000000000000107, -1.8000000000000007, 2.0999999999999996, -0.09999999999999964, 0.3000000000000007, 1.5999999999999996, 4.5, 1.1000000000000014, -1.5, -1.1000000000000014, -2.5, 4.0, -0.6999999999999993, -5.700000000000001, 0.8000000000000007, -1.4000000000000004, 0.0]
```


7. Define umbrales para clasificar los días como fríos, templados o cálidos y explica tu decisión.

Dependiendo de la estación podemos tomar varios umbrales:
- En invierno tendríamos:
  - Frío: Menos de 10ºC.
  - Templado: Entre 10ºC y 17ºC.
  - Cálido: Más de 17ºC.
- En primavera tendríamos:
  - Frío: Menos de 14ºC.
  - Templado: Entre 14ºC y 21ºC.
  - Cálido: Más de 21ºC.
- En verano tendríamos:
  - Frío: Menos de 22ºC.
  - Templado: Entre 22ºC y 29ºC.
  - Cálido: Más de 30ºC.
- En otoño tendríamos:
  - Frío: Menos de 13ºC.
  - Templado: Entre 13ºC y 20ºC.
  - Cálido: Más de 20ºC.

Mi decisión ha sido tomada viendo el histórico de temperaturas de la ciudad y analizando las mismas.

## 6. Relaciona cada valor con su fecha.

Las temperaturas están asociadas a fechas. Organiza los datos en una colección de registros que conserve, como mínimo, la fecha y las temperaturas media, máxima y mínima. Crea el siguiente diccionario, donde una entrada del mismo sería:

```python
fecha: {
'media': media,
'maxima': maxima,
'minima': minima
}
```

Comprueba que puedes mostrar un registro completo, localizar el día con la media más alta y calcular la amplitud térmica diaria (máxima menos mínima).

```python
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

```

## 7. Analiza el periodo.

- Media aritmética: es el valor que obtenemos al sumar todas las temperaturas y dividir el resultado entre el número de temperaturas.



- Mediana: es el valor que queda en el centro cuando ordenamos todas las temperaturas de menor a mayor (si tenemos un número impar de temperaturas, la mediana es el valor central, si tenemos un número par, la mediana es la media de los dos valores centrales)



- Valor máximo y mínimo: son, respectivamente, el mayor y el menor valor del conjunto.



- Rango: es la diferencia entre el valor máximo y el valor mínimo.



- Varianza: es una medida que indica cuánto se alejan, en conjunto, los valores respecto a la media, para calcularla, se determina la diferencia entre cada temperatura y la media, se elevan esas diferencias al cuadrado y se calcula su promedio.



- Desviación típica: es la raíz cuadrada de la varianza. Nos permite medir la dispersión de los valores.


