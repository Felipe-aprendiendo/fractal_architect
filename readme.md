# Fractal Architect

## Descripción del Proyecto

**Fractal Architect** es un videojuego educativo de puzzles fractales desarrollado completamente mediante IA (vibe coding) como proyecto universitario. El jugador debe comprender y replicar patrones fractales matemáticos en una interfaz visual minimalista.

## Características

- **5 niveles** con fractales únicos: Sierpinski, árbol binario, tablero recursivo, cruces fractales y diamantes
- **Desafiante pero accesible**: Mecánicas simples con profundidad matemática
- **Gráficos minimalistas**: Interfaz 2D limpia y clara
- **Verificación en tiempo real**: Sistema de precisión que muestra tu progreso
- **Sistema de progreso**: Guarda los niveles completados
- **Educativo**: Aprende sobre fractales y recursividad jugando

## Requisitos del Sistema

- Python 3.7 o superior
- Pygame 2.0 o superior
- Sistema operativo: Windows, macOS o Linux

## Estructura del Proyecto

```
fractal_architect/
│
├── main.py              # Motor principal del juego
├── config.py            # Configuración global (colores, dimensiones)
├── fractals.py          # Generadores de fractales recursivos
├── levels.py            # Definición de los 5 niveles
├── ui.py                # Componentes de interfaz (botones, cuadrículas)
├── verification.py      # Sistema de verificación de soluciones
└── README.md            # Este archivo
```

## Instalación y Ejecución

### Paso 1: Instalar Python

**Windows:**
1. Descarga Python desde [python.org](https://www.python.org/downloads/)
2. Durante la instalación, marca "Add Python to PATH"
3. Completa la instalación

**macOS:**
```bash
# Usando Homebrew
brew install python3
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install python3 python3-pip
```

### Paso 2: Instalar Pygame

Abre una terminal/cmd y ejecuta:

```bash
pip install pygame
```

O si tienes múltiples versiones de Python:

```bash
pip3 install pygame
```

### Paso 3: Ejecutar el Juego

1. Descarga todos los archivos del proyecto en una carpeta
2. Abre una terminal en esa carpeta
3. Ejecuta:

```bash
python main.py
```

O en algunos sistemas:

```bash
python3 main.py
```

## Cómo Jugar

### Controles

- **Click izquierdo**: Activa/desactiva celdas en tu cuadrícula
- **Botón "Verificar"**: Comprueba si tu solución es correcta
- **Botón "Limpiar"**: Borra todas las celdas de tu cuadrícula
- **Botón "Volver"**: Regresa al selector de niveles

### Objetivo

1. Observa el **patrón objetivo** (cuadrícula naranja de la derecha)
2. Lee la **descripción del fractal** en la parte superior
3. **Replica el patrón** haciendo click en las celdas de tu cuadrícula (izquierda, azul)
4. Verifica tu solución cuando creas que está correcta
5. La **barra de precisión** te muestra qué tan cerca estás (100% = victoria)

### Niveles

1. **Alfombra de Sierpinski**: Divide en 9 y elimina el centro recursivamente
2. **Árbol Binario**: Estructura de bifurcación fractal
3. **Tablero Recursivo**: Patrón de ajedrez que se subdivide
4. **Cruces Fractales**: Cruces que generan más cruces
5. **Diamantes Infinitos**: Diamantes que crean diamantes en sus vértices

## Arquitectura Técnica

### Módulo: config.py
Define todas las constantes del juego: colores RGB, dimensiones de pantalla, tamaños de fuente, posiciones de cuadrículas y configuración de niveles. Centraliza la configuración para facilitar modificaciones.

### Módulo: fractals.py
Contiene 5 funciones generadoras de fractales:
- `generate_sierpinski_carpet()`: Alfombra de Sierpinski mediante recursión
- `generate_binary_tree()`: Árbol fractal con bifurcaciones
- `generate_checkerboard_fractal()`: Tablero recursivo
- `generate_cross_pattern()`: Cruces fractales
- `generate_diamond_fractal()`: Diamantes recursivos

Cada función retorna una matriz 2D de booleanos (True = celda activa).

### Módulo: levels.py
Define la clase `Level` y la lista `LEVELS` con los 5 niveles del juego. Cada nivel especifica:
- Nombre y descripción
- Tipo de fractal a generar
- Tamaño de cuadrícula
- Parámetros específicos del fractal

### Módulo: ui.py
Componentes visuales reutilizables:
- **Clase Button**: Botones interactivos con hover
- **Clase Grid**: Cuadrícula interactiva/de solo lectura
- Funciones auxiliares para dibujar texto y barras de progreso

### Módulo: verification.py
Sistema de verificación:
- `verify_solution()`: Compara cuadrícula del jugador con objetivo
- `calculate_accuracy()`: Calcula porcentaje de precisión
- `get_differences()`: Identifica celdas incorrectas

### Módulo: main.py
Motor principal del juego:
- **Clase Game**: Maneja estados (MENU, LEVEL_SELECT, PLAYING, VICTORY, COMPLETE)
- Bucle principal con eventos, actualización y renderizado
- Gestión de transiciones entre pantallas
- Lógica de progreso y guardado de niveles completados

## Resolución de Problemas

**Problema: "pygame no encontrado"**
```bash
pip install --upgrade pygame
```

**Problema: "Python no reconocido"**
- Verifica que Python esté en el PATH del sistema
- Reinicia la terminal después de instalar Python

**Problema: El juego va lento**
- Cierra otras aplicaciones
- Reduce FPS en `config.py` (línea FPS = 30)

**Problema: La ventana no aparece**
- Verifica que tu sistema soporte Pygame
- Actualiza los drivers de tu tarjeta gráfica

## Créditos

- **Desarrollo**: Claude (Anthropic) mediante vibe coding
- **Proyecto**: Universitario - Desarrollo de videojuegos con IA
- **Tecnología**: Python 3 + Pygame
- **Licencia**: Proyecto educativo de código abierto

## Contacto y Contribuciones

Este es un proyecto educativo. Si deseas expandirlo:
1. Agrega nuevos fractales en `fractals.py`
2. Crea niveles en `levels.py`
3. Modifica colores y estilos en `config.py`

---

**¡Disfruta construyendo fractales y explorando la belleza de las matemáticas recursivas!**



********************** ADICIONAL ********************************
Para usar el entorno virtual del proyecto, ejecutar desde el terminal:
.\venv\Scripts\activate

Para ejecutar el juego:
python main.py
