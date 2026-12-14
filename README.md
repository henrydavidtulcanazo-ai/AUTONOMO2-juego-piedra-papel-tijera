# Piedra, Papel o Tijera

## Proyecto Integrador – Lógica de Programación

| Información académica | Detalle |
| --- | --- |
| Universidad | Universidad Internacional del Ecuador (UIDE) |
| Facultad | Ingenierías Digitales y Tecnologías Emergentes |
| Carrera | Ingeniería en Sistemas de Información |
| Asignatura | Lógica de Programación |
| Estudiante | Henry David Tulcanazo Guerrero |
| Docente | MSc. Estefanía Heredia |
| Fecha | 13 de diciembre de 2026 |

**Versión:** Proyecto Integrador · Aplicación de estructuras de datos y funciones.

**Accesos:** [Código fuente](ht_piedra_papel_tijera.py) · [Diagramas](diagramas/) · [Evidencias](evidencias/) · [Documentación anterior del Autónomo 2](https://github.com/henrydavidtulcanazo-ai/AUTONOMO2-juego-piedra-papel-tijera/blob/dd2bd9d/README.md).

**Documento académico:** [Informe final en PDF](documentacion/Informe_Final_Proyecto_Integrador_HT.pdf)

## Índice

1. [Introducción](#1-introducción)
2. [Objetivos](#2-objetivos)
3. [Descripción y alcance del programa](#3-descripción-y-alcance-del-programa)
4. [Entorno de desarrollo y diseño del software](#4-entorno-de-desarrollo-y-diseño-del-software)
5. [Desarrollo del programa](#5-desarrollo-del-programa)
6. [Instalación y ejecución](#6-instalación-y-ejecución)
7. [Evaluación y pruebas](#7-evaluación-y-pruebas)
8. [Análisis crítico y decisiones de desarrollo](#8-análisis-crítico-y-decisiones-de-desarrollo)
9. [Aporte creativo y relación con la carrera](#9-aporte-creativo-y-relación-con-la-carrera)
10. [Implicaciones, limitaciones y mejoras futuras](#10-implicaciones-limitaciones-y-mejoras-futuras)
11. [Conclusiones](#11-conclusiones)
12. [Referencias y documentación técnica](#12-referencias-y-documentación-técnica)
13. [Repositorio del proyecto](#13-repositorio-del-proyecto)

---

## 1. Introducción

El proyecto consiste en desarrollar un juego interactivo de Piedra, Papel o Tijera en Python, en el que una persona juega contra la computadora mediante una consola. A partir de un problema cotidiano se construyó una solución que permite practicar la lógica, la toma de decisiones, el manejo de información y la comprobación del comportamiento de un programa.

En el Autónomo 1 se realizó el análisis previo, se definieron los requisitos funcionales y se propusieron diagramas de funcionalidad y arquitectura. En el Autónomo 2 se implementó el juego con variables, operadores, condiciones, ciclos, validación de entradas, generación de números aleatorios y marcador acumulado. La versión del Proyecto Integrador conserva esa base e incorpora los contenidos de la Unidad 4: estructuras de datos y funciones.

La ampliación no consiste en cambiar las reglas del juego, sino en organizar mejor el código y aportar nuevas funcionalidades: mostrar las elecciones de ambos participantes, registrar los empates, conservar un historial de rondas durante la sesión y determinar el resultado de la partida completa. Se actualizó la representación gráfica de la lógica y se realizaron pruebas manuales y controladas, tanto en Spyder como en la Terminal.

## 2. Objetivos

### 2.1. Objetivo general

Desarrollar y evaluar una versión mejorada del juego Piedra, Papel o Tijera mediante Python, integrando los conocimientos de Lógica de Programación y documentando el proceso de diseño, implementación y validación mediante diagramas, evidencias y control de versiones.

### 2.2. Objetivos específicos

- Conservar la lógica funcional implementada en el Autónomo 2 y mejorar la organización del código.
- Aplicar tuplas, listas y diccionarios de acuerdo con la naturaleza de los datos del programa.
- Separar responsabilidades mediante funciones con y sin parámetros y valores de retorno.
- Validar las entradas de jugada y continuidad antes de procesarlas.
- Registrar los resultados, presentar el marcador acumulado y comunicar el ganador final.
- Actualizar los diagramas para representar el flujo principal y los procesos específicos.
- Verificar las nueve combinaciones posibles y otros comportamientos mediante pruebas reproducibles.
- Documentar las mejoras, los resultados y las limitaciones mediante Git y GitHub.

## 3. Descripción y alcance del programa

### 3.1. Reglas del juego

- Piedra vence a Tijera.
- Papel vence a Piedra.
- Tijera vence a Papel.
- Si ambos participantes eligen la misma opción, se produce un empate.

La numeración del menú es 1 = Piedra, 2 = Papel, 3 = Tijera. La computadora genera su elección mediante `random.randint(1, 3)`.

### 3.2. Requisitos y trazabilidad funcional

| Requisito | Funcionalidad | Implementación actual |
| --- | --- | --- |
| RF1 | Iniciar partida | Inicialización de datos y bienvenida. |
| RF2 | Seleccionar jugada | `mostrar_menu()` y `solicitar_jugada()`. |
| RF3 | Generar elección de la computadora | `generar_jugada()`. |
| RF4 | Comparar ambas elecciones | `determinar_resultado(jugada, computadora)`. |
| RF5 | Determinar victoria, derrota o empate | Condiciones dentro de `determinar_resultado()`. |
| RF6 | Mostrar las elecciones y el resultado | Acceso a la tupla `opciones` y mensajes del flujo principal. |
| RF7 | Repetir o finalizar | `preguntar_continuar()`, ciclo principal y `mostrar_resultados_finales()`. |
| Ampliación | Mantener marcador e historial | `registrar_resultado()` y `mostrar_marcador()`. |
| Ampliación | Determinar el resultado de toda la partida | `mostrar_resultados_finales()`. |

### 3.3. Alcance

El programa está dirigido a un jugador que compite contra la computadora. Permite jugar varias rondas, validar datos, mostrar las elecciones, registrar resultados y consultar el resumen final. Funciona localmente sin conexión a Internet para jugar. Los datos se conservan en memoria durante una ejecución y se reinician al iniciar otra. No incluye cuentas, bases de datos, multijugador en línea ni interfaz gráfica.

## 4. Entorno de desarrollo y diseño del software

### 4.1. Herramientas utilizadas

| Herramienta | Versión o tipo | Finalidad |
| --- | --- | --- |
| Python | 3.12.16 | Lenguaje de programación. |
| Spyder | 6.1.5 | Edición, ejecución y pruebas del código. |
| Anaconda | Entorno base | Administración del intérprete de Python. |
| macOS / Terminal | Entorno local | Ejecución independiente del IDE y operaciones de Git. |
| Git | 2.54.0 (Apple Git, según entorno utilizado) | Control de versiones. |
| GitHub | Repositorio público | Publicación del software y documentación. |
| Draw.io | diagrams.net | Elaboración de diagramas de flujo editables. |
| `random` | Biblioteca estándar de Python | Generación pseudoaleatoria de la jugada de la computadora. |

Se mantuvo el entorno del Autónomo 2 para garantizar continuidad. El programa no requiere instalar paquetes externos para ejecutarse. Anaconda y Spyder facilitan el desarrollo, pero no son requisitos obligatorios para jugar desde la consola.

### 4.2. Organización del repositorio

```text
AUTONOMO2-juego-piedra-papel-tijera/
├── diagramas/
│   ├── diagrama_flujo_piedra papel o tijera_HT.drawio
│   ├── diagrama_flujo_Piedra Papel o Tijera_HT.png
│   └── Diagrama_Flujo_Proyecto_Integrador_HT.drawio
├── evidencias/
│   ├── Evidencia_01_Ejecucion_General_Spyder.png
│   ├── Evidencia_02_Validacion_Entradas.png
│   ├── Evidencia_03_Pruebas_Nueve_Combinaciones.png
│   ├── Evidencia_04_Victoria_Final_Jugador.png
│   ├── Evidencia_05_Victoria_Final_Computadora.png
│   ├── Evidencia_06_Empate_Final.png
│   ├── Evidencia_07_Reinicio_Programa.png
│   ├── Evidencia_08_Marcador_Historial.png
│   └── Evidencia_09_Ejecucion_Terminal.png
├── ht_piedra_papel_tijera.py
├── README.md
└── .gitignore
```

Se conserva el nombre original del archivo Python para que Git registre su evolución. Los diagramas anteriores se mantienen como antecedente, mientras que el nuevo archivo Draw.io representa la versión integradora. Las copias de respaldo personales no forman parte de la estructura de entrega.

### 4.3. Arquitectura conceptual y organización lógica

El programa se mantiene en un único archivo Python. Su organización es modular a nivel de funciones, no de archivos independientes. La separación conceptual distingue:

| Responsabilidad | Elementos |
| --- | --- |
| Interacción con el usuario | Menú, solicitudes, validación y presentación de resultados. |
| Lógica del juego | Comparación de jugadas y determinación de victoria, derrota o empate. |
| Generación aleatoria | Función que obtiene la opción de la computadora. |
| Gestión de información | Tupla de opciones, diccionario del marcador y lista del historial. |
| Coordinación | Ciclo principal que invoca las funciones en el orden correspondiente. |

Esta organización facilita analizar cada responsabilidad por separado sin incorporar una arquitectura más compleja que la necesaria para el alcance académico.

### 4.4. Diagramas de flujo

**Versión actual:** [Abrir o descargar el archivo editable de Draw.io con cinco páginas](diagramas/Diagrama_Flujo_Proyecto_Integrador_HT.drawio). Para visualizarlo, descargar el archivo desde GitHub y abrirlo en [diagrams.net](https://app.diagrams.net/).

| Página | Contenido | Relación con el código |
| --- | --- | --- |
| 01 - Flujo principal | Inicialización, ciclo, llamadas a funciones y cierre. | Secuencia principal y ocho funciones. |
| 02 - Validación de entradas | Repetición de solicitudes cuando el dato es incorrecto. | `solicitar_jugada()` y `preguntar_continuar()`. |
| 03 - Determinación del resultado | Comparación y retorno de los resultados posibles. | `determinar_resultado()`. |
| 04 - Registro de resultados | Incremento de la clave correspondiente y registro en la lista. | `registrar_resultado()`. |
| 05 - Resultados finales | Presentación del total, historial y ganador final. | `mostrar_resultados_finales()`. |

Los diagramas conservan la simbología del diseño anterior: terminales para inicio y fin, paralelogramos para entradas y salidas, rectángulos para procesos, rombos para decisiones y flechas para la dirección del flujo. Se incorpora el símbolo de proceso predefinido para representar llamadas a funciones.

**Antecedente – Autónomo 2:** [Diagrama original editable](diagramas/diagrama_flujo_piedra%20papel%20o%20tijera_HT.drawio).

<details>
<summary>Ver imagen del diagrama original del Autónomo 2 (versión histórica)</summary>

![Diagrama de flujo del Autónomo 2](diagramas/diagrama_flujo_Piedra%20Papel%20o%20Tijera_HT.png)

</details>


### Diagramas complementarios del Proyecto Integrador

#### Diagrama de funcionalidad

El diagrama representa las interacciones del jugador con el sistema, desde el inicio de la partida hasta la consulta de los resultados finales.

![Diagrama de funcionalidad](diagramas/Diagrama_Funcional_Proyecto_Integrador_HT.png)

#### Diagrama de arquitectura de software

El diagrama representa la organización lógica del programa, la separación de responsabilidades mediante funciones y la utilización de tuplas, listas y diccionarios.

![Diagrama de arquitectura](diagramas/Diagrama_Arquitectura_Proyecto_Integrador_HT.png)

## 5. Desarrollo del programa

### 5.1. Fundamentos de programación aplicados

| Concepto | Aplicación |
| --- | --- |
| Variables y tipos de datos | Guardar las jugadas, el resultado y la opción de continuidad. |
| Entrada y salida | `input()` para solicitar datos y `print()` para mostrar información. |
| Conversión de tipos | `int(jugada)` después de validar el texto. |
| Operadores aritméticos | Sumar puntos y calcular índices con `jugada - 1`. |
| Operadores relacionales | `==`, `!=` y `>` para comparar valores. |
| Operador lógico | `and` para combinar condiciones. |
| Condicionales | `if`, `elif` y `else` para clasificar resultados. |
| Ciclos | `while` para repetir rondas y validar las entradas. |
| Biblioteca `random` | `randint(1, 3)` para generar una elección. |
| Estructuras de datos | Tupla, lista y diccionario. |
| Funciones | `def`, parámetros, argumentos y `return` cuando corresponde. |

### 5.2. Estructuras de datos — Unidad 4

Las tres estructuras se inicializan antes de ejecutar la partida:

```python
opciones = ("Piedra", "Papel", "Tijera")
historial = []
marcador = {"Jugador": 0, "Computadora": 0, "Empates": 0}
```

| Estructura | Característica | Justificación |
| --- | --- | --- |
| Tupla `opciones` | Secuencia ordenada e inmutable. | Las tres opciones son fijas. Se accede a su nombre mediante un índice sin modificar su contenido. |
| Lista `historial` | Secuencia ordenada y modificable. | Permite agregar un resultado por ronda con `append()` y consultar el total mediante `len()`. |
| Diccionario `marcador` | Asociación entre claves y valores. | Agrupa las tres puntuaciones en una sola estructura e identifica cada contador por su nombre. |

Python comienza a contar los índices desde cero. Por ello `opciones[jugada - 1]` relaciona la selección 1 con Piedra, la 2 con Papel y la 3 con Tijera. La jugada de la computadora utiliza el mismo mecanismo.

El diccionario registra victorias del jugador, victorias de la computadora y empates. La lista conserva el orden en que ocurrieron las rondas. Un resultado válido se registra una sola vez en ambas estructuras. El total de rondas debe coincidir con la suma de los tres contadores.

### 5.3. Funciones — Unidad 4

Una función agrupa instrucciones asociadas a una responsabilidad. Los parámetros reciben los datos necesarios y los argumentos son los valores enviados al llamar a la función. `return` devuelve información cuando el flujo principal necesita utilizarla posteriormente.

| Función | Parámetros | Retorno | Responsabilidad |
| --- | --- | --- | --- |
| `mostrar_menu()` | Ninguno | Sin retorno explícito | Mostrar las tres opciones. |
| `solicitar_jugada()` | Ninguno | Entero (1, 2 o 3) | Solicitar, validar y convertir la jugada. |
| `generar_jugada()` | Ninguno | Entero (1, 2 o 3) | Generar la elección pseudoaleatoria. |
| `determinar_resultado()` | `jugada`, `computadora` | Texto: Victoria, Derrota o Empate | Comparar ambas opciones. |
| `registrar_resultado()` | `resultado`, `marcador`, `historial` | Sin retorno explícito | Modificar los contadores y agregar el resultado. |
| `mostrar_marcador()` | `marcador` | Sin retorno explícito | Presentar los tres contadores acumulados. |
| `preguntar_continuar()` | Ninguno | Texto: `si` o `no` | Validar la decisión de continuar. |
| `mostrar_resultados_finales()` | `marcador`, `historial` | Sin retorno explícito | Presentar el resumen y el ganador final. |

Por ejemplo, en `determinar_resultado(jugada, computadora)` se reciben dos valores enteros y se devuelve un texto. En cambio, `registrar_resultado(resultado, marcador, historial)` actualiza la lista y el diccionario recibidos como argumentos, sin necesitar un retorno explícito. Esta separación facilita comprobar la lógica del juego sin depender de una partida aleatoria.

### 5.4. Entrada, procesamiento y salida

| Etapa | Información |
| --- | --- |
| Entrada | Jugada del usuario y respuesta de continuidad. |
| Procesamiento | Validación, conversión a entero, generación de jugada, comparación y registro. |
| Salida | Elecciones, resultado de ronda, marcador acumulado, historial, total y resultado final. |

### 5.5. Validación de entradas y ciclos

La función `solicitar_jugada()` trabaja inicialmente con texto y repite la solicitud mientras el valor no sea exactamente `1`, `2` o `3`. De esta manera se evita convertir una entrada inválida mediante `int()`. La función `preguntar_continuar()` acepta únicamente `si` y `no`, en minúsculas y sin tilde. El ciclo principal continúa mientras la variable `continuar` sea igual a `si`. Una respuesta inválida no inicia una nueva ronda ni modifica el marcador.

### 5.6. Determinación y registro de resultados

Primero se verifica la igualdad de las jugadas. Si no coinciden, se comprueban las tres condiciones de victoria del jugador. Las demás combinaciones válidas corresponden a una derrota. La función devuelve una categoría; otra función registra el resultado en el diccionario y la lista. Así se evita mezclar la decisión de la ronda con la actualización de datos.

Al finalizar, se compara el número de victorias del jugador con el de la computadora. Si son iguales, la partida termina en empate, incluso si ninguna ronda individual fue empatada.

### 5.7. Flujo principal

```python
continuar = "si"
while continuar == "si":
    mostrar_menu()
    jugada = solicitar_jugada()
    computadora = generar_jugada()
    print("\nEl jugador eligió:", opciones[jugada - 1])
    print("La computadora eligió:", opciones[computadora - 1])
    resultado = determinar_resultado(jugada, computadora)
    print("Resultado de la ronda:", resultado)
    registrar_resultado(resultado, marcador, historial)
    mostrar_marcador(marcador)
    continuar = preguntar_continuar()
mostrar_resultados_finales(marcador, historial)
```

Fragmento explicativo del flujo de ejecución. El [archivo fuente](ht_piedra_papel_tijera.py) contiene la inicialización, las definiciones de las funciones y los comentarios en español que explican las instrucciones ejecutables.

## 6. Instalación y ejecución

### 6.1. Requisitos

- Python 3 instalado (desarrollo y pruebas en Python 3.12.16).
- Una terminal o un entorno como Spyder.
- Git únicamente si se desea clonar y gestionar el repositorio.

### 6.2. Clonar y ejecutar desde la Terminal

```bash
git clone https://github.com/henrydavidtulcanazo-ai/AUTONOMO2-juego-piedra-papel-tijera.git
cd AUTONOMO2-juego-piedra-papel-tijera
python ht_piedra_papel_tijera.py
```

Si el intérprete del sistema se invoca como `python3`, usar `python3 ht_piedra_papel_tijera.py`. Si ya se dispone del repositorio, basta con ingresar a su carpeta y ejecutar el archivo.

### 6.3. Ejecución mediante Spyder

1. Abrir Spyder con el entorno de Python correspondiente.
2. Abrir `ht_piedra_papel_tijera.py`.
3. Ejecutar el archivo completo y utilizar la consola IPython.
4. Seleccionar una opción del menú, observar el resultado y responder si se desea continuar.

### 6.4. Instrucciones de uso

Ingresar `1`, `2` o `3`. Después de cada ronda, consultar las elecciones, el resultado y el marcador. Escribir `si` para continuar o `no` para finalizar. El programa solicita nuevamente las entradas que no cumplen estas condiciones.

### 6.5. Ejemplo de ejecución observada

En la prueba desde Terminal se jugaron dos rondas, con una victoria y una derrota del jugador. El marcador final fue 1–1, sin rondas empatadas; por tanto, el resultado de la partida fue empate.

```text
========== RESULTADOS FINALES ==========
Total de rondas: 2
Victorias del jugador: 1
Derrotas del jugador: 1
Empates: 0
Historial de rondas: ['Victoria', 'Derrota']
La partida terminó en empate.
¡Gracias por jugar!
```

[Ver evidencia de la ejecución desde Terminal](evidencias/Evidencia_09_Ejecucion_Terminal.png).

## 7. Evaluación y pruebas

### 7.1. Estrategia de evaluación

Se utilizaron pruebas manuales de partidas completas y llamadas controladas a funciones desde la consola de Spyder. Las primeras permiten comprobar la interacción entre los procesos; las segundas permiten suministrar entradas específicas para verificar resultados que no se pueden garantizar en una partida aleatoria.

### 7.2. Nueve combinaciones posibles

La tabla compara el resultado esperado según las reglas con el resultado observado al llamar directamente a `determinar_resultado(jugada, computadora)`.

| Jugador | Computadora | Esperado | Observado |
| --- | --- | --- | --- |
| Piedra (1) | Piedra (1) | Empate | Empate |
| Piedra (1) | Papel (2) | Derrota | Derrota |
| Piedra (1) | Tijera (3) | Victoria | Victoria |
| Papel (2) | Piedra (1) | Victoria | Victoria |
| Papel (2) | Papel (2) | Empate | Empate |
| Papel (2) | Tijera (3) | Derrota | Derrota |
| Tijera (3) | Piedra (1) | Derrota | Derrota |
| Tijera (3) | Papel (2) | Victoria | Victoria |
| Tijera (3) | Tijera (3) | Empate | Empate |

**Resultado: 9 de 9 combinaciones correctas (100 % de los casos válidos de comparación de jugadas).** [Evidencia 03](evidencias/Evidencia_03_Pruebas_Nueve_Combinaciones.png).

La prueba cubre las combinaciones válidas de esa función, no todos los posibles comportamientos del programa. La proporción de tres victorias, tres derrotas y tres empates describe la tabla lógica; no representa una medición estadística de la generación aleatoria.

### 7.3. Casos de prueba y evidencias

| ID | Caso y resultado observado | Estado | Evidencia |
| --- | --- | --- | --- |
| P01 | Partida en Spyder de dos rondas: una victoria y un empate; resultado final favorable al jugador. | Conforme | [01](evidencias/Evidencia_01_Ejecucion_General_Spyder.png) |
| P02 | Rechazo de seis jugadas inválidas (`0`, `4`, `-1`, `hola`, `2.5`, entrada vacía) y aceptación de `1`. Rechazo de tres respuestas inválidas de continuidad (`talvez`, `SI`, `sí`) y aceptación de `no`. | Conforme | [02](evidencias/Evidencia_02_Validacion_Entradas.png) |
| P03 | Las nueve combinaciones válidas produjeron el resultado esperado. | Conforme | [03](evidencias/Evidencia_03_Pruebas_Nueve_Combinaciones.png) |
| P04 | Datos controlados: jugador 2, computadora 1, empates 1; gana el jugador. | Conforme | [04](evidencias/Evidencia_04_Victoria_Final_Jugador.png) |
| P05 | Datos controlados: jugador 1, computadora 2, empates 1; gana la computadora. | Conforme | [05](evidencias/Evidencia_05_Victoria_Final_Computadora.png) |
| P06 | Datos controlados: jugador 1, computadora 1, empates 2; partida empatada. | Conforme | [06](evidencias/Evidencia_06_Empate_Final.png) |
| P07 | Nueva ejecución sin reiniciar manualmente la consola: una ronda empatada y contadores correspondientes a esa nueva partida. | Conforme | [07](evidencias/Evidencia_07_Reinicio_Programa.png) |
| P08 | Registro controlado de cinco resultados: Victoria, Derrota, Empate, Victoria, Empate. Marcador 2–1 y dos empates; historial en orden y longitud 5. | Conforme | [08](evidencias/Evidencia_08_Marcador_Historial.png) |
| P09 | Ejecución desde Terminal: dos rondas, una victoria, una derrota, ningún empate individual y resultado final empatado. | Conforme | [09](evidencias/Evidencia_09_Ejecucion_Terminal.png) |

### 7.4. Interpretación de resultados

- Los nueve grupos de pruebas documentados se completaron con los resultados esperados.
- Se verificaron doce casos controlados de clasificación: nueve combinaciones de jugadas y tres posibles resultados finales (jugador, computadora o empate).
- La validación de entradas evitó que los valores incorrectos se procesaran como jugadas o respuestas válidas.
- En el registro controlado de cinco rondas se comprobó la coherencia entre el diccionario y la lista: 2 + 1 + 2 = 5.
- El reinicio del programa confirmó que las estructuras se inicializan nuevamente para cada ejecución.
- La ejecución desde Terminal comprobó el funcionamiento sin depender de Spyder.

No se detectaron fallos en los casos documentados. Esto no garantiza ausencia de errores en todas las situaciones: las pruebas fueron manuales y controladas, no un conjunto automatizado exhaustivo ni una evaluación estadística del generador aleatorio.

### 7.5. Galería de evidencias

<details>
<summary>01. Ejecución general en Spyder</summary>

![Ejecución general](evidencias/Evidencia_01_Ejecucion_General_Spyder.png)

</details>

<details>
<summary>02. Validación de entradas incorrectas</summary>

![Validación de entradas](evidencias/Evidencia_02_Validacion_Entradas.png)

</details>

<details>
<summary>03. Nueve combinaciones de jugadas</summary>

![Pruebas de combinaciones](evidencias/Evidencia_03_Pruebas_Nueve_Combinaciones.png)

</details>

<details>
<summary>04. Victoria final del jugador</summary>

![Victoria final](evidencias/Evidencia_04_Victoria_Final_Jugador.png)

</details>

<details>
<summary>05. Victoria final de la computadora</summary>

![Victoria computadora](evidencias/Evidencia_05_Victoria_Final_Computadora.png)

</details>

<details>
<summary>06. Empate final</summary>

![Empate final](evidencias/Evidencia_06_Empate_Final.png)

</details>

<details>
<summary>07. Reinicio del programa</summary>

![Reinicio](evidencias/Evidencia_07_Reinicio_Programa.png)

</details>

<details>
<summary>08. Marcador e historial</summary>

![Marcador e historial](evidencias/Evidencia_08_Marcador_Historial.png)

</details>

<details>
<summary>09. Ejecución desde Terminal</summary>

![Ejecución Terminal](evidencias/Evidencia_09_Ejecucion_Terminal.png)

</details>

## 8. Análisis crítico y decisiones de desarrollo

### 8.1. Comparación de versiones

| Aspecto | Autónomo 2 | Proyecto Integrador |
| --- | --- | --- |
| Organización del código | Lógica concentrada en el ciclo principal. | Ocho funciones con responsabilidades específicas. |
| Opciones de juego | Mensajes del menú y números. | Tupla fija para asociar números y nombres. |
| Marcador | Variables independientes para jugador y computadora. | Diccionario con tres contadores. |
| Empates | Mensaje de resultado. | Registro explícito en el marcador. |
| Elecciones | No se mostraba explícitamente la elección de la computadora. | Se muestran ambas elecciones. |
| Historial de rondas | No incluido. | Lista ordenada durante la ejecución. |
| Cierre de la partida | Marcador y despedida. | Total, victorias, derrotas, empates, historial y ganador final. |
| Diagramas | Diagrama general. | Flujo principal y cuatro diagramas complementarios. |
| Validación | Comprobación de entradas y análisis lógico. | Evidencias de ejecución, casos controlados y pruebas de integración manuales. |

### 8.2. Decisiones y dificultades

Separar la determinación del resultado de la actualización del marcador permite comprobar la primera función con datos específicos y evita mezclar responsabilidades. La tupla se eligió porque las opciones son constantes; la lista, porque el historial crece; y el diccionario, porque cada contador debe identificarse claramente.

Una dificultad del juego es que no se puede garantizar qué elección generará la computadora en una partida normal. Para verificar todas las combinaciones sin modificar el algoritmo de generación, se utilizaron llamadas directas a la función de comparación. Los datos controlados también permitieron comprobar las tres posibilidades de finalización y el registro acumulado.

Se mantuvo la validación estricta de las respuestas para respetar los conceptos practicados en clase. Esta decisión simplifica la lógica, aunque obliga al usuario a ingresar exactamente las opciones indicadas. Se mantuvo también el uso de un solo archivo porque la modularidad mediante funciones es suficiente para el tamaño del proyecto.

### 8.3. Coherencia entre análisis, diseño e implementación

El diseño inicial estableció la interacción entre el jugador y el sistema. El Autónomo 2 transformó esa propuesta en un programa ejecutable. La versión integradora amplió la organización interna y completó la visualización de ambas jugadas. Los nuevos diagramas representan los procesos que se incorporaron y las pruebas permiten contrastar los requisitos con el comportamiento observado.

## 9. Aporte creativo y relación con la carrera

El aporte del proyecto no radica en inventar un juego nuevo, sino en transformar un problema sencillo en una solución informática estructurada, verificable y documentada. La incorporación de un historial y un resumen final mejora la información disponible para el jugador, mientras que las funciones facilitan comprender, mantener y comprobar el código.

La actividad se relaciona con Ingeniería en Sistemas de Información porque reúne análisis de requisitos, representación de procesos, selección de estructuras de datos, implementación de algoritmos, evaluación de resultados y gestión de versiones. Estas competencias pueden trasladarse a soluciones más complejas que requieran separar responsabilidades, validar información y conservar evidencia del funcionamiento.

## 10. Implicaciones, limitaciones y mejoras futuras

### 10.1. Implicaciones

El programa tiene un propósito educativo y recreativo. Facilita practicar decisiones, ciclos, funciones y manejo de datos en un entorno accesible. No solicita datos personales ni requiere servicios externos durante una partida. Su diseño local reduce la infraestructura necesaria, pero no implica que se hayan realizado auditorías de seguridad, accesibilidad o rendimiento.

### 10.2. Limitaciones de la versión actual

- Interfaz exclusivamente de consola.
- Un jugador contra la computadora, con opciones fijas.
- Marcador e historial temporales; no se guardan al cerrar el programa.
- Respuestas estrictas: solo `si` o `no`, sin mayúsculas ni tilde; las demás se rechazan.
- No existe un límite predefinido de rondas ni un modo de partida al mejor de un número determinado.
- La validación está orientada a entradas normales de consola; no se ha implementado manejo específico de interrupciones externas o cierre inesperado.
- Las pruebas no incluyen mediciones estadísticas de aleatoriedad, rendimiento o cobertura automatizada.

### 10.3. Mejoras futuras (no implementadas)

Normalizar entradas, añadir modalidades de partida, incorporar una interfaz gráfica, guardar el historial de forma permanente y automatizar pruebas. Estas posibilidades requerirían conocimientos y decisiones adicionales, por lo que no se presentan como funcionalidades actuales.

## 11. Conclusiones

El desarrollo del Proyecto Integrador permitió consolidar los fundamentos de Lógica de Programación y comprender cómo una solución inicialmente secuencial puede organizarse mediante funciones. La incorporación de estructuras de datos respondió a necesidades concretas: mantener opciones fijas, registrar resultados en orden y agrupar puntuaciones.

La actualización de los diagramas permitió representar la relación entre el flujo general y los procesos específicos. La comparación de las nueve combinaciones y las pruebas de resultados finales confirmaron la coherencia de los algoritmos en los escenarios evaluados. Las pruebas de entradas, registro, reinicio y ejecución desde Terminal complementaron esa validación.

El uso de Git y GitHub permitió conservar los antecedentes y documentar la evolución del código. El proyecto demuestra la importancia de analizar, diseñar, implementar, probar y documentar una solución, reconociendo sus límites y distinguiendo los resultados observados de las mejoras que aún podrían realizarse.

## 12. Referencias y documentación técnica

- Universidad Internacional del Ecuador. (2026). *Material de clase de Lógica de Programación: fundamentos, diagramas de flujo, estructuras condicionales y repetitivas, y repositorios de código* [Material de clase].
- Universidad Internacional del Ecuador. (2026). *Unidad 4: Estructuras de datos* [Diapositivas de clase].
- Universidad Internacional del Ecuador. (2026). *Unidad 4: Funciones* [Diapositivas de clase].
- Python Software Foundation. (s. f.). *Más herramientas para control de flujo*. https://docs.python.org/es/3.12/tutorial/controlflow.html
- Python Software Foundation. (s. f.). *Estructuras de datos*. https://docs.python.org/es/3.12/tutorial/datastructures.html
- Python Software Foundation. (s. f.). *Funciones incorporadas*. https://docs.python.org/es/3.12/library/functions.html
- Python Software Foundation. (s. f.). *random: Generar números pseudoaleatorios*. https://docs.python.org/es/3.12/library/random.html
- Git. (s. f.). *Documentación oficial de Git*. https://git-scm.com/docs
- GitHub. (s. f.). *Acerca de los archivos README*. https://docs.github.com/es/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes
- Spyder IDE. (s. f.). *Documentación oficial de Spyder*. https://docs.spyder-ide.org/
- diagrams.net. (s. f.). *Documentación de draw.io*. https://www.drawio.com/doc/

## 13. Repositorio del proyecto

**Repositorio público:** https://github.com/henrydavidtulcanazo-ai/AUTONOMO2-juego-piedra-papel-tijera

**URL de clonación y entrega (.git):** https://github.com/henrydavidtulcanazo-ai/AUTONOMO2-juego-piedra-papel-tijera.git

El nombre del repositorio se conserva para mantener la continuidad con el Autónomo 2. La evolución del software puede consultarse en el historial de commits. La [versión anterior del README](https://github.com/henrydavidtulcanazo-ai/AUTONOMO2-juego-piedra-papel-tijera/blob/dd2bd9d/README.md) se mantiene como antecedente histórico.

---

**Autor:** Henry David Tulcanazo Guerrero.  
**Proyecto Integrador – Lógica de Programación.**  
**Universidad Internacional del Ecuador – 2026.**
