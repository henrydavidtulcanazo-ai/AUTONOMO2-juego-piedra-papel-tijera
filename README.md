# Piedra, Papel o Tijera

## Autónomo 2 – Lógica de Programación

| Información académica | Detalle |
| --- | --- |
| Universidad | Universidad Internacional del Ecuador (UIDE) |
| Facultad | Ingenierías Digitales y Tecnologías Emergentes |
| Carrera | Ingeniería en Sistemas de Información |
| Asignatura | Lógica de Programación |
| Estudiante | Henry David Tulcanazo Guerrero |
| Docente | MSc. Estefania Heredia |
| Año | 2026 |

---

## 1. Introducción

El presente proyecto consiste en el desarrollo de un programa interactivo del juego Piedra, Papel o Tijera, en el cual el usuario compite contra la computadora mediante una interfaz de consola.

El proyecto toma como antecedente el análisis realizado en el Autónomo 1 y se centra en la implementación práctica del software durante el Autónomo 2, aplicando los conocimientos adquiridos en las primeras unidades de la asignatura Lógica de Programación.

Para su desarrollo se utilizaron variables, tipos de datos, operadores relacionales y lógicos, estructuras condicionales, estructuras repetitivas, validación de entradas y generación de números aleatorios.

El programa incorpora un marcador acumulado, permite realizar varias rondas y controla las entradas incorrectas del usuario, con la finalidad de proporcionar una experiencia sencilla, comprensible y funcional.

## 2. Objetivos

### 2.1. Objetivo general

Analizar e implementar las funcionalidades y la arquitectura del juego Piedra, Papel o Tijera mediante el lenguaje de programación Python, aplicando los conocimientos adquiridos durante las semanas de clase y utilizando herramientas de desarrollo y control de versiones.

### 2.2. Objetivos específicos

- Representar la lógica del programa mediante un diagrama de flujo.
- Configurar un entorno de desarrollo adecuado para la programación en Python.
- Implementar las funcionalidades principales mediante estructuras condicionales y repetitivas.
- Validar las entradas del usuario para evitar errores durante la ejecución.
- Implementar un marcador acumulado durante la partida.
- Organizar y documentar el código fuente mediante comentarios descriptivos.
- Utilizar Git y GitHub para gestionar y publicar los archivos del proyecto.
- Evaluar el funcionamiento del programa mediante pruebas y análisis lógico.

---

## 3. Descripción y alcance del programa

Piedra, Papel o Tijera es un juego de tres opciones en el que el resultado depende de la comparación entre las elecciones de dos participantes.

En esta implementación, uno de los participantes es el usuario y el otro es la computadora, cuya elección se genera aleatoriamente.

### Reglas del juego

- Piedra vence a Tijera.
- Papel vence a Piedra.
- Tijera vence a Papel.
- Si ambas elecciones son iguales, se produce un empate.

### Funcionalidades implementadas

| Funcionalidad | Descripción |
| --- | --- |
| Iniciar partida | Presenta el mensaje de bienvenida e inicializa las variables. |
| Seleccionar jugada | Permite elegir Piedra, Papel o Tijera mediante los números 1, 2 y 3. |
| Validar entrada | Comprueba que la opción ingresada sea válida. |
| Jugar ronda | Genera aleatoriamente la elección de la computadora. |
| Determinar resultado | Compara las elecciones y determina victoria, derrota o empate. |
| Actualizar marcador | Acumula los puntos obtenidos por cada participante. |
| Jugar nuevamente | Permite continuar sin perder el marcador acumulado. |
| Finalizar juego | Presenta el marcador final y un mensaje de despedida. |

### Alcance y limitaciones

El programa está diseñado para ejecutarse localmente mediante una consola y permite jugar contra la computadora.

El marcador se conserva únicamente durante la ejecución del programa. No se incluyen bases de datos, cuentas de usuario, partidas multijugador en línea ni interfaces gráficas.

La elección de la computadora se almacena internamente para determinar el resultado, aunque no se muestra explícitamente en la consola.

Estas limitaciones responden al alcance académico de la actividad y permiten concentrar el desarrollo en los fundamentos de la lógica de programación.

---

## 4. Paso 1. Inicio del desarrollo de software y configuración del entorno

### 4.1. Herramientas y tecnologías utilizadas

| Herramienta | Versión o tipo | Finalidad |
| --- | --- | --- |
| Python | 3.12.16 | Lenguaje de programación. |
| Spyder | 6.1.5 | Entorno de desarrollo integrado (IDE). |
| Anaconda | Distribución de Python | Administración del entorno de desarrollo. |
| Draw.io | diagrams.net | Elaboración del diagrama de flujo. |
| Git | 2.54.0 | Control de versiones del proyecto. |
| GitHub | Repositorio público | Almacenamiento y publicación del proyecto. |
| macOS | Sistema operativo | Entorno de ejecución y desarrollo. |
| Markdown | Formato de documentación | Elaboración del archivo README.md. |

### 4.2. Justificación de las herramientas seleccionadas

Se seleccionó Python por su sintaxis legible y por la facilidad con la que permite representar algoritmos mediante variables, operadores, condiciones y bucles.

Aunque existen otros lenguajes de programación, como Java y C++, Python resulta adecuado para esta actividad porque permite concentrarse en la resolución lógica del problema sin incorporar una estructura sintáctica innecesariamente compleja.

Spyder fue seleccionado como entorno de desarrollo porque integra un editor de código, una consola de ejecución y un explorador de variables. Estas herramientas facilitan la identificación de errores y la comprensión del comportamiento del programa.

Draw.io permitió representar gráficamente la secuencia de instrucciones, decisiones y ciclos antes de trasladarlos al código fuente.

Finalmente, Git y GitHub permitieron gestionar los cambios del proyecto y publicar los archivos en un repositorio accesible para su revisión académica.

### 4.3. Configuración del repositorio

Se creó un repositorio público en GitHub denominado:

**AUTONOMO2-juego-piedra-papel-tijera**

El repositorio se clonó en el equipo local mediante Git, siguiendo el procedimiento estudiado en clase.

```bash
git clone https://github.com/henrydavidtulcanazo-ai/AUTONOMO2-juego-piedra-papel-tijera.git
```

Posteriormente, se ingresó a la carpeta del proyecto:

```bash
cd AUTONOMO2-juego-piedra-papel-tijera
```

Una vez incorporados el código fuente y los archivos del diagrama de flujo, se utilizaron los siguientes comandos:

```bash
git add .
git commit -m "Agregar diagrama de flujo y codigo Python del juego"
git push origin main
```

La comprobación del estado del repositorio se realizó mediante:

```bash
git status
```

Este procedimiento permitió verificar que los cambios locales fueron publicados correctamente en GitHub.

### 4.4. Estructura del repositorio

```text
AUTONOMO2-juego-piedra-papel-tijera/
│
├── diagramas/
│   ├── diagrama_flujo_Piedra Papel o Tijera_HT.png
│   └── diagrama_flujo_piedra papel o tijera_HT.drawio
│
├── .gitignore
├── README.md
└── ht_piedra_papel_tijera.py
```

| Archivo o carpeta | Descripción |
| --- | --- |
| `ht_piedra_papel_tijera.py` | Archivo principal que contiene el código ejecutable del juego. |
| `diagramas/` | Carpeta que contiene los archivos del diseño lógico. |
| Archivo `.png` | Representación visual del diagrama de flujo. |
| Archivo `.drawio` | Versión editable del diagrama de flujo. |
| `.gitignore` | Archivo destinado a excluir elementos innecesarios del control de versiones. |
| `README.md` | Documentación general, técnica y académica del proyecto. |

### 4.5. Diagrama de flujo

El diagrama de flujo representa la secuencia lógica del programa, desde su inicio hasta la presentación del marcador final.

Su elaboración permitió identificar las entradas, los procesos, las decisiones, las salidas y las estructuras repetitivas necesarias para implementar el juego.

![Diagrama de flujo del juego Piedra, Papel o Tijera](diagramas/diagrama_flujo_Piedra%20Papel%20o%20Tijera_HT.png)

**Figura 1.** Diagrama de flujo del programa Piedra, Papel o Tijera. Elaboración propia.

[Consultar la versión editable del diagrama de flujo](diagramas/diagrama_flujo_piedra%20papel%20o%20tijera_HT.drawio)

### 4.6. Simbología utilizada

| Símbolo | Color | Función |
| --- | --- | --- |
| Terminal | Verde | Representa el inicio y el fin del algoritmo. |
| Paralelogramo | Azul | Representa las entradas y salidas de información. |
| Rectángulo | Naranja | Representa los procesos y las asignaciones. |
| Rombo | Amarillo | Representa las decisiones y condiciones lógicas. |
| Flechas | Líneas de conexión | Indican la dirección del flujo del algoritmo. |

La diferenciación mediante colores facilita la identificación visual de cada elemento, mientras que las conexiones permiten seguir las posibles rutas de ejecución.

### 4.7. Relación entre el diagrama de flujo y el código

| Elemento del diagrama | Implementación en Python |
| --- | --- |
| Inicio del programa | Ejecución del archivo Python. |
| Mensaje de bienvenida | `print()` |
| Inicialización del marcador | `puntos_jugador = 0` y `puntos_computadora = 0` |
| Selección de jugada | `input()` |
| Validación de opciones | `while` y operador `and` |
| Conversión de datos | `int()` |
| Generación de jugada aleatoria | `random.randint(1, 3)` |
| Comprobación de empate | `if jugada == computadora` |
| Determinación de victoria | Condicional `if` con operadores `and` y `or`. |
| Determinación de derrota | `else` |
| Actualización de puntos | Operador aritmético `+` |
| Repetición de rondas | `while continuar == "si"` |
| Validación de continuidad | Bucle `while` |
| Marcador final y despedida | `print()` |
| Fin | Finalización de la ejecución. |

Esta correspondencia permite comprender cómo una representación gráfica de un algoritmo se transforma en instrucciones ejecutables.

### 4.8. Avance inicial del desarrollo

El desarrollo comenzó con la identificación de las funcionalidades principales y la elaboración del diagrama de flujo.

Posteriormente, se trasladaron las instrucciones del algoritmo a Python, comenzando por el mensaje de bienvenida, la inicialización de variables, el menú de opciones y la recepción de la jugada del usuario.

A partir de esta estructura se incorporaron las validaciones, las reglas del juego, la generación aleatoria de jugadas, el marcador acumulado y la repetición de rondas.

---

## 5. Paso 2. Desarrollo del programa seleccionado

### 5.1. Lenguaje de programación

El programa fue desarrollado en Python utilizando principalmente los contenidos correspondientes a las primeras unidades de Lógica de Programación.

Se empleó un enfoque de programación estructurada, mediante instrucciones secuenciales, estructuras de selección y estructuras repetitivas.

La implementación se concentra en un único archivo Python, organizado mediante bloques de código, indentación y comentarios descriptivos.

### 5.2. Organización lógica del software

Aunque el código se encuentra en un solo archivo, sus responsabilidades pueden distinguirse de la siguiente manera:

| Componente lógico | Responsabilidad |
| --- | --- |
| Interfaz de consola | Recibe las elecciones y presenta los mensajes al usuario. |
| Validación de datos | Comprueba que las entradas sean correctas. |
| Generador aleatorio | Obtiene una jugada para la computadora. |
| Lógica del juego | Aplica las reglas y determina el resultado. |
| Gestión del marcador | Actualiza y conserva los puntos durante la partida. |
| Control de ejecución | Permite repetir las rondas o finalizar el programa. |

Esta organización constituye una separación conceptual de responsabilidades, no una división física en módulos independientes.

### 5.3. Variables utilizadas

| Variable | Tipo de dato | Función |
| --- | --- | --- |
| `puntos_jugador` | Entero (`int`) | Almacena los puntos del jugador. |
| `puntos_computadora` | Entero (`int`) | Almacena los puntos de la computadora. |
| `continuar` | Cadena (`str`) | Controla la repetición o finalización del juego. |
| `jugada` | Cadena y posteriormente entero | Almacena y convierte la elección validada del usuario. |
| `computadora` | Entero (`int`) | Almacena la elección aleatoria de la computadora. |

### 5.4. Operadores utilizados

| Operador | Tipo | Aplicación |
| --- | --- | --- |
| `=` | Asignación | Almacenar valores en variables. |
| `==` | Relacional | Comparar elecciones y respuestas. |
| `!=` | Relacional | Identificar entradas diferentes de las permitidas. |
| `and` | Lógico | Comprobar simultáneamente varias condiciones. |
| `or` | Lógico | Evaluar diferentes combinaciones ganadoras. |
| `+` | Aritmético | Incrementar los puntos del marcador. |

### 5.5. Entrada, procesamiento y salida

El funcionamiento del programa puede analizarse mediante tres etapas fundamentales.

**Entrada:** el usuario ingresa un número del 1 al 3 y posteriormente responde si desea continuar jugando.

**Procesamiento:** el programa valida las entradas, genera una jugada aleatoria, compara las elecciones y actualiza el marcador.

**Salida:** el programa muestra el resultado de cada ronda, el marcador acumulado, los mensajes de validación y el marcador final.

### 5.6. Estructuras condicionales

Las estructuras `if` y `else` permiten determinar el resultado de cada ronda.

Primero se comprueba si las elecciones son iguales. Si esta condición se cumple, se presenta un empate.

Cuando las elecciones son diferentes, se evalúan las tres combinaciones que representan una victoria del jugador:

```python
if (jugada == 1 and computadora == 3) or (jugada == 2 and computadora == 1) or (jugada == 3 and computadora == 2):
```

Si ninguna de estas combinaciones se cumple y previamente se descartó el empate, el resultado corresponde a una victoria de la computadora.

Esta organización evita repetir condiciones innecesarias y permite cubrir las nueve combinaciones posibles del juego.

### 5.7. Estructuras repetitivas

Se utilizaron tres estructuras repetitivas `while`, cada una con una responsabilidad específica.

| Bucle | Finalidad |
| --- | --- |
| Bucle principal | Repetir las rondas mientras el jugador desee continuar. |
| Validación de jugada | Solicitar nuevamente la elección cuando no sea válida. |
| Validación de continuidad | Solicitar una respuesta válida antes de continuar o finalizar. |

Se seleccionó `while` en lugar de `for` porque no se conoce anticipadamente la cantidad de rondas que realizará el jugador ni el número de intentos necesarios para ingresar una opción válida.

### 5.8. Validación de entradas

La función `input()` recibe inicialmente los datos como cadenas de texto.

Por esta razón, se decidió comprobar la jugada antes de convertirla a un número entero.

```python
while jugada != "1" and jugada != "2" and jugada != "3":
```

Una vez validada la entrada, se realiza la conversión:

```python
jugada = int(jugada)
```

Este procedimiento evita que una entrada como una letra o una opción fuera del rango permitido provoque un error de conversión o una ronda incorrecta.

También se valida la respuesta de continuidad mediante:

```python
while continuar != "si" and continuar != "no":
```

El programa acepta las respuestas `si` y `no`, escritas en minúsculas y sin tilde.

### 5.9. Generación de números aleatorios

Como complemento a los conocimientos estudiados en clase, se investigó el módulo `random` de la biblioteca estándar de Python.

```python
import random
```

La función utilizada fue:

```python
computadora = random.randint(1, 3)
```

Esta instrucción genera un número entero pseudoaleatorio entre 1 y 3, incluyendo ambos extremos.

Cada número representa una opción del juego:

| Número | Jugada |
| --- | --- |
| 1 | Piedra |
| 2 | Papel |
| 3 | Tijera |

Se seleccionó este procedimiento porque permite representar las tres opciones mediante números enteros sin incorporar estructuras de datos más avanzadas.

### 5.10. Gestión del marcador

Los puntos del jugador y de la computadora se inicializan antes del bucle principal.

```python
puntos_jugador = 0
puntos_computadora = 0
```

Cuando uno de los participantes gana, su marcador aumenta en un punto.

En caso de empate, ninguno de los marcadores se modifica.

La inicialización fuera del bucle permite conservar los resultados de las rondas anteriores y presentar un marcador acumulado durante toda la partida.

### 5.11. Documentación del código

El código fuente incorpora comentarios descriptivos en español antes de las instrucciones, explicando la finalidad de las variables, condiciones, ciclos, procesos y mensajes.

Esta decisión facilita la lectura del programa, su revisión académica y la comprensión de la relación entre el código y el diagrama de flujo.

[Consultar el código fuente completo](ht_piedra_papel_tijera.py)

---

## 6. Instalación y ejecución del programa

### 6.1. Requisitos

- Tener Python 3 instalado.
- Disponer de una terminal o un entorno de desarrollo compatible con Python.
- Descargar o clonar los archivos del repositorio.

El programa utiliza únicamente el módulo `random`, incluido en la biblioteca estándar de Python. Por lo tanto, no requiere instalar bibliotecas externas.

### 6.2. Ejecución mediante Spyder

1. Abrir Anaconda Navigator.
2. Iniciar Spyder.
3. Seleccionar la opción para abrir un archivo.
4. Localizar la carpeta del repositorio.
5. Abrir el archivo `ht_piedra_papel_tijera.py`.
6. Presionar el botón Ejecutar o Run.
7. Interactuar con el programa mediante la consola.

**Archivo principal que debe abrirse:**

`ht_piedra_papel_tijera.py`

### 6.3. Ejecución mediante terminal

Ingresar a la carpeta del proyecto y ejecutar:

```bash
python3 ht_piedra_papel_tijera.py
```

En un entorno donde el comando `python` corresponda a Python 3, también puede ejecutarse mediante:

```bash
python ht_piedra_papel_tijera.py
```

### 6.4. Instrucciones para jugar

1. Ejecutar el programa.
2. Seleccionar una de las tres opciones disponibles:
   - 1: Piedra.
   - 2: Papel.
   - 3: Tijera.
3. Consultar el resultado y el marcador acumulado.
4. Escribir `si` para realizar otra ronda.
5. Escribir `no` para finalizar y consultar el marcador final.

### 6.5. Ejemplo ilustrativo de ejecución

```text
Bienvenido al juego Piedra, Papel o Tijera

1. Piedra
2. Papel
3. Tijera

Selecciona una opción (escribe 1,2 o 3): 1

¡Ganaste!

Marcador acumulado
Jugador: 1
Computadora: 0

¿Deseas jugar nuevamente? (si/no): no

Marcador final
Jugador: 1
Computadora: 0

¡Muchas gracias por jugar!
```

El resultado presentado es ilustrativo, debido a que la elección de la computadora se genera aleatoriamente en cada ronda.

---

## 7. Evaluación y pruebas del programa

### 7.1. Análisis de las combinaciones posibles

Para comprobar la cobertura de las reglas del juego, se analizaron las nueve combinaciones posibles entre las elecciones del jugador y de la computadora.

| Jugador | Computadora: Piedra | Computadora: Papel | Computadora: Tijera |
| --- | --- | --- | --- |
| Piedra | Empate | Derrota | Victoria |
| Papel | Victoria | Empate | Derrota |
| Tijera | Derrota | Victoria | Empate |

El análisis permite identificar:

- Tres combinaciones de empate.
- Tres combinaciones de victoria del jugador.
- Tres combinaciones de victoria de la computadora.

La estructura condicional implementada contempla estas nueve posibilidades.

Esta tabla corresponde a una verificación lógica de las condiciones y no implica que las nueve combinaciones hayan sido ejecutadas individualmente durante las pruebas manuales.

### 7.2. Casos de prueba funcionales

| Caso | Entrada o situación | Resultado esperado |
| --- | --- | --- |
| CP01 | Ingresar 1, 2 o 3. | Aceptar la jugada y ejecutar la ronda. |
| CP02 | Ingresar un número fuera del rango. | Mostrar un mensaje de error y solicitar otra opción. |
| CP03 | Ingresar letras en lugar de números. | Rechazar la entrada sin interrumpir el programa. |
| CP04 | Ambas elecciones son iguales. | Mostrar empate sin incrementar los puntos. |
| CP05 | El jugador obtiene una combinación ganadora. | Incrementar un punto al jugador. |
| CP06 | La computadora obtiene una combinación ganadora. | Incrementar un punto a la computadora. |
| CP07 | Ingresar `si`. | Iniciar otra ronda conservando el marcador. |
| CP08 | Ingresar una respuesta de continuidad incorrecta. | Solicitar nuevamente una respuesta válida. |
| CP09 | Ingresar `no`. | Mostrar el marcador final y finalizar. |

### 7.3. Evaluación del funcionamiento

Durante el desarrollo se realizaron pruebas manuales de ejecución en Spyder, incluyendo entradas numéricas válidas, entradas incorrectas, repetición de rondas y finalización del programa.

También se comprobó la conservación del marcador durante varias rondas.

El análisis de las condiciones permitió complementar estas pruebas mediante la revisión de las nueve combinaciones posibles del juego.

La evaluación se centró en los siguientes criterios:

- Corrección de las reglas del juego.
- Validación de las entradas.
- Conservación del marcador.
- Claridad de los mensajes.
- Correspondencia entre el diagrama y el código.
- Legibilidad y documentación del programa.

---

## 8. Análisis crítico y decisiones de desarrollo

Durante la implementación se consideraron diferentes alternativas para resolver las funcionalidades del programa.

| Alternativas consideradas | Decisión adoptada | Justificación |
| --- | --- | --- |
| Bucle `for` o `while`. | Utilizar `while`. | La cantidad de rondas depende de la decisión del usuario. |
| Convertir directamente la entrada o validarla primero. | Validar antes de convertir. | Evita errores cuando se ingresan letras u opciones incorrectas. |
| Evaluar individualmente las nueve combinaciones o agruparlas. | Comprobar empate, victoria y derrota. | Reduce condiciones repetitivas y conserva la claridad lógica. |
| Mostrar únicamente el resultado o conservar puntos. | Incorporar marcador acumulado. | Permite realizar varias rondas dentro de una misma partida. |
| Utilizar elecciones fijas o aleatorias para la computadora. | Generar números aleatorios. | Evita establecer una secuencia fija de jugadas. |
| Interfaz gráfica o consola. | Utilizar una consola. | Prioriza los fundamentos de programación y el alcance académico. |
| Dividir el código en funciones propias o utilizar bloques estructurados. | Utilizar bloques estructurados. | Mantiene la implementación dentro de los conocimientos estudiados hasta esta etapa. |

La documentación oficial de Python presenta herramientas que permiten desarrollar soluciones más complejas mediante funciones, estructuras de datos y otras técnicas.

Sin embargo, incorporar todas estas posibilidades no necesariamente mejora una solución introductoria. En este proyecto se priorizó la comprensión del algoritmo, la claridad del código y la aplicación de los contenidos estudiados.

Desde esta perspectiva, la mejor solución para la actividad no es necesariamente la que utiliza más herramientas, sino aquella que resuelve correctamente el problema y permite justificar cada instrucción utilizada.

## 9. Aporte creativo y relación con la Ingeniería en Sistemas de Información

El aporte del proyecto consiste en transformar las reglas de un juego tradicional en un sistema informático interactivo, incorporando mecanismos de validación, repetición de rondas y seguimiento de resultados.

La propuesta integra diferentes conocimientos en una solución funcional:

- Pensamiento algorítmico para representar las reglas del juego.
- Modelado mediante diagramas de flujo.
- Programación estructurada para implementar las decisiones.
- Validación de datos para controlar entradas incorrectas.
- Gestión de información mediante variables y marcadores.
- Control de versiones para organizar el desarrollo.
- Documentación técnica para facilitar la comprensión y revisión del software.

Estos elementos se relacionan directamente con la Ingeniería en Sistemas de Información, debido a que permiten comprender cómo un problema puede analizarse, representarse, implementarse, verificarse y documentarse mediante herramientas informáticas.

El proyecto no pretende crear un juego completamente nuevo, sino aplicar y combinar conocimientos de programación para obtener una solución propia, comprensible y funcional dentro del alcance académico establecido.

## 10. Limitaciones y posibles mejoras futuras

La versión actual cumple las funcionalidades principales establecidas para esta etapa de desarrollo.

Como posibilidades de ampliación se consideran:

- Mostrar explícitamente la jugada seleccionada por la computadora.
- Aceptar respuestas en mayúsculas o con tilde.
- Incorporar diferentes modalidades de partida.
- Implementar funciones propias para separar responsabilidades.
- Desarrollar una interfaz gráfica.
- Incorporar un historial permanente de resultados.

Estas propuestas corresponden a posibles mejoras futuras y no forman parte de las funcionalidades implementadas en la versión actual.

---

## 11. Conclusiones

El desarrollo del programa Piedra, Papel o Tijera permitió aplicar los conocimientos adquiridos en Lógica de Programación mediante la transformación de un problema cotidiano en un algoritmo representado gráficamente y posteriormente implementado en Python.

La elaboración del diagrama de flujo facilitó la organización de las instrucciones, la identificación de decisiones y la representación de los ciclos necesarios para controlar el comportamiento del programa.

La implementación de estructuras condicionales permitió determinar los resultados de las rondas, mientras que las estructuras repetitivas hicieron posible validar las entradas y continuar jugando sin reiniciar el marcador.

La investigación complementaria del módulo `random` permitió incorporar una elección pseudoaleatoria para la computadora, ampliando los conocimientos estudiados sin aumentar innecesariamente la complejidad del código.

Asimismo, la utilización de Git y GitHub permitió comprender la importancia del control de versiones, la organización de archivos y la publicación de proyectos de software.

Finalmente, el análisis lógico y las pruebas manuales permitieron evaluar el comportamiento del programa e identificar posibles mejoras. Se concluye que una solución informática no depende únicamente de escribir código, sino también de analizar el problema, seleccionar herramientas apropiadas, justificar las decisiones, verificar los resultados y documentar el proceso de desarrollo.

---

## 12. Referencias y documentación técnica

- Universidad Internacional del Ecuador. (2026). *Material de clase de Lógica de Programación: fundamentos de programación, diagramas de flujo, estructuras condicionales y repetitivas, y repositorios de código*.

- Python Software Foundation. (s. f.). *Más herramientas para control de flujo*. https://docs.python.org/es/3.12/tutorial/controlflow.html

- Python Software Foundation. (s. f.). *Funciones incorporadas*. https://docs.python.org/es/3.12/library/functions.html

- Python Software Foundation. (s. f.). *random: Generar números pseudoaleatorios*. https://docs.python.org/es/3.12/library/random.html

- Git. (s. f.). *Documentación oficial de Git*. https://git-scm.com/docs

- GitHub. (s. f.). *Acerca de los archivos README*. https://docs.github.com/es/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes

- Spyder IDE. (s. f.). *Documentación oficial de Spyder*. https://docs.spyder-ide.org/

- diagrams.net. (s. f.). *Documentación de draw.io*. https://www.drawio.com/doc/

---

## 13. Repositorio del proyecto

**Repositorio público en GitHub:**

https://github.com/henrydavidtulcanazo-ai/AUTONOMO2-juego-piedra-papel-tijera

**Enlace HTTPS para clonación y entrega:**

https://github.com/henrydavidtulcanazo-ai/AUTONOMO2-juego-piedra-papel-tijera.git

---

**Autor:** Henry David Tulcanazo Guerrero.

**Proyecto académico – Lógica de Programación.**

**Universidad Internacional del Ecuador – 2026.**
