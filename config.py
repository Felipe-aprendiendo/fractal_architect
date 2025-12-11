"""
config.py
Configuración global del juego Fractal Architect.
Define colores, dimensiones de pantalla, tamaños de fuente y parámetros de juego.
"""

# Dimensiones de la ventana
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 700
FPS = 60

# Colores (RGB)
COLOR_BACKGROUND = (20, 20, 30)
COLOR_TEXT = (220, 220, 220)
COLOR_BUTTON = (60, 60, 80)
COLOR_BUTTON_HOVER = (80, 80, 100)
COLOR_BUTTON_TEXT = (255, 255, 255)
COLOR_GRID_LINE = (50, 50, 70)
COLOR_CELL_ACTIVE = (100, 200, 255)
COLOR_CELL_INACTIVE = (40, 40, 50)
COLOR_TARGET_ACTIVE = (255, 200, 100)
COLOR_SUCCESS = (100, 255, 100)
COLOR_ERROR = (255, 100, 100)

# Tamaños de fuente
FONT_TITLE = 48
FONT_SUBTITLE = 32
FONT_BUTTON = 24
FONT_SMALL = 18

# Configuración de la cuadrícula de juego
GRID_SIZE = 400  # Tamaño en píxeles del área de juego
GRID_POSITION_X = 50  # Posición X de la cuadrícula del jugador
GRID_POSITION_Y = 150  # Posición Y
TARGET_POSITION_X = 550  # Posición X de la cuadrícula objetivo
TARGET_POSITION_Y = 150  # Posición Y

# Configuración de niveles
MAX_LEVELS = 5

# Botones
BUTTON_WIDTH = 200
BUTTON_HEIGHT = 50
BUTTON_MARGIN = 20