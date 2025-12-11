"""
levels.py
Define los niveles del juego.
Cada nivel especifica el tipo de fractal, tamaño de cuadrícula, 
descripción y parámetros específicos.
"""

class Level:
    """
    Representa un nivel del juego.
    
    Attributes:
        number: Número del nivel (1-5)
        name: Nombre descriptivo del nivel
        description: Instrucciones para el jugador
        fractal_type: Tipo de fractal a generar
        grid_size: Tamaño de la cuadrícula (NxN)
        params: Parámetros adicionales para el generador de fractales
    """
    
    def __init__(self, number, name, description, fractal_type, grid_size, params=None):
        self.number = number
        self.name = name
        self.description = description
        self.fractal_type = fractal_type
        self.grid_size = grid_size
        self.params = params if params else {}
    
    def get_title(self):
        """Retorna el título completo del nivel"""
        return f"Nivel {self.number}: {self.name}"


# Definición de los 5 niveles del juego
LEVELS = [
    Level(
        number=1,
        name="Alfombra de Sierpinski",
        description="Replica el patrón de la alfombra de Sierpinski.\nDivide en 9 cuadrados y elimina el centro, recursivamente.",
        fractal_type='sierpinski',
        grid_size=27,  # 3^3 para permitir 2 iteraciones
        params={'iterations': 2}
    ),
    
    Level(
        number=2,
        name="Árbol Binario",
        description="Construye el árbol binario fractal.\nCada rama se divide en dos ramas más pequeñas.",
        fractal_type='binary_tree',
        grid_size=32,  # 2^5 para mejor visualización
        params={}
    ),
    
    Level(
        number=3,
        name="Tablero Recursivo",
        description="Replica el patrón de tablero de ajedrez fractal.\nCada cuadrado se subdivide en un nuevo tablero.",
        fractal_type='checkerboard',
        grid_size=32,  # 2^5
        params={'depth': 3}
    ),
    
    Level(
        number=4,
        name="Cruces Fractales",
        description="Construye el patrón de cruces recursivas.\nCada cruz genera 4 cruces más pequeñas en sus cuadrantes.",
        fractal_type='cross',
        grid_size=27,  # 3^3
        params={}
    ),
    
    Level(
        number=5,
        name="Diamantes Infinitos",
        description="Replica el patrón de diamantes fractales.\nCada diamante genera 4 diamantes en sus vértices.",
        fractal_type='diamond',
        grid_size=33,  # Número impar para centrar bien
        params={}
    )
]


def get_level(level_number):
    """
    Obtiene un nivel por su número.
    
    Args:
        level_number: Número del nivel (1-5)
    
    Returns:
        Objeto Level o None si no existe
    """
    if 1 <= level_number <= len(LEVELS):
        return LEVELS[level_number - 1]
    return None


def get_total_levels():
    """Retorna el número total de niveles disponibles"""
    return len(LEVELS)