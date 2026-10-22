# Nombre del proyecto: Automatización de pruebas de la aplicación web Urban Routes 
**Descripción**
Como parte del aprendizaje del Bootcamp de Tripleten se tiene como reto que los QA en formación pongan en practica la  automatización de las pruebas de una aplicación web, mediante pruebas de funcionalidad asociada a la operación normal que experimentaria un usuario al solicitar un servicio de taxi  

**Requisitos:**

* Instalación de python

* Activar Git y GitHub

**Etapas previas**
1. Conectar el GitHub: Enlazar la cuenta de GitHub a TripleTen
2. Clonar el repositorio en el computador de trabajo: se debe crear el repositorio qa-project-Urban-Routes-es siguiendo las indicaciones
cd ~
mkdir projects
cd projects
Luego clonar el repositorio con SSH,asi: git clone git@github.com:username/qa-project-Urban-Routes-es.git
3. Trabaja con el proyecto de forma local: se debe emplear Pycharm

**Proceso**

1. Iniciar el servidor continuamente para evitar errores durante la corrida de las pruebas

2. Organizar la estructura documental para que su funcionalidad sea optima y organizada en caso de que se presenten mas clases en una aplicación, que seria lo mas comun. Por lo anterio se establece los siguientes lineamientos
-Python Package llamado data donde se ubica el python file data.py que contiene los datos referencia que se utilizaran en las pruebas
-Python Package llamado Pages donde se ubica el python file Urban_routes_page.py, que contiene los localizadores y funciones generados para la ejecución de las pruebas
-Directorio llamado test contiene el python file test_urban_routes.py donde se evidencian las 8 pruebas de operación para class TestUrbanRoutes
-Python Package nombrado utils que alberga el python file retrive_code.py que se utiliza como prueba complementaria estandar, este código devuelve un número de confirmación de teléfono como un string

3. Utilizar la metodologia sugerida por personal especializado, como se describe a continuación:

Paso 1. localizar el elemento: es el paso principal para la generacion de las pruebas, se debe garantizar que es unico dentro de la estructura DOM.
Se debe buscar el elemento en la pantalla, por lo tanto ejecutar:
-Abrir Chrome Development Tools
-Identificar su etiqueta y atributos
-Seleccionar el selector
-Verificar que el localizador sea el unico en la estructura DOM, dando clic en "Inspeccionar", luego seleccionar la pestaña "Elementos", usar las teclas Ctrol+F y activar la busqueda. Inspeccionar que el selector corresponda con el campo de interes
-Crear un variable tipo tupla, agregar el selector y el localizador

Paso 2 Obtener el elemento: Copia el nombre del elemento del paso 1 y crea un metodo que inicie con la palabra get_nombre_del_elemento(self):

Paso 3. Realizar la acción con el elemento: tener como referencia los siguientes condicionales
SETTER: se usa cuando es un campo de texto , asi set_nombre_del_elemento(self) y metodo send_keys()
CLICKER: util para un boton o un link, uso el nombre click_nombre_del_elemento(self): y metodo click()
READER: cuando el objetivo es leer alguna propiedad del elemento, emplear la palabra reader_nombre_del_elemento(self):
y los metodos get_property('value'), get_property('checked') o .text

4. Diseñar las pruebas: se sugiere hacer las pruebas en el aplicativo web inicialmente para identificar los pasos secuenciales que se deben aplicar para lograr el resultado final.
Una vez completado la estructura se sugiere de forma individual correr los ensayos usando la opción Debug y sus iconos asociados, esto facilitara la lectura de fallos de manera puntual

5. Generar las 8 pruebas obligatorias establecidas para evaluar la operación de la aplicación web para solicitar un servicio de taxi

7. Adicionar el archivo README.md al proyecto

