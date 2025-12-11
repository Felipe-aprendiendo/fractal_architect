"""
fractals.py
Contiene las funciones generadoras de fractales.
Cada función recibe un tamaño de cuadrícula y devuelve una matriz booleana
que representa el patrón fractal (True = celda activa, False = celda inactiva).
"""

def generate_sierpinski_carpet(size, iterations=2):
    """
    Genera la Alfombra de Sierpinski.
    Divide recursivamente en 9 cuadrados y elimina el central.
    
    Args:
        size: Tamaño de la cuadrícula (debe ser potencia de 3)
        iterations: Número de iteraciones recursivas
    
    Returns:
        Lista 2D de booleanos representando el fractal
    """
    grid = [[True for _ in range(size)] for _ in range(size)]
    
    def remove_center(x, y, s):
        """Elimina el cuadrado central de una región 3x3"""
        if s <= 1:
            return
        
        third = s // 3
        # Eliminar el cuadrado central
        for i in range(y + third, y + 2 * third):
            for j in range(x + third, x + 2 * third):
                if 0 <= i < size and 0 <= j < size:
                    grid[i][j] = False
        
        # Recursión en los 8 cuadrados restantes
        if s > 3:
            for dy in range(3):
                for dx in range(3):
                    if dy != 1 or dx != 1:  # Saltar el centro
                        remove_center(x + dx * third, y + dy * third, third)
    
    remove_center(0, 0, size)
    return grid


def generate_binary_tree(size):
    """
    Genera un patrón de árbol binario fractal.
    Divide recursivamente en mitades y crea patrones de bifurcación.
    
    Args:
        size: Tamaño de la cuadrícula (potencia de 2 recomendada)
    
    Returns:
        Lista 2D de booleanos representando el fractal
    """
    grid = [[False for _ in range(size)] for _ in range(size)]
    
    def draw_tree(x, y, width, height):
        """Dibuja recursivamente un árbol binario"""
        if width < 2 or height < 2:
            return
        
        # Dibujar línea vertical (tronco)
        mid_x = x + width // 2
        for i in range(y, y + height):
            if 0 <= i < size and 0 <= mid_x < size:
                grid[i][mid_x] = True
        
        # Ramas izquierda y derecha (mitad superior)
        new_height = height // 2
        if new_height >= 2:
            draw_tree(x, y, width // 2, new_height)
            draw_tree(x + width // 2, y, width // 2, new_height)
    
    draw_tree(0, 0, size, size)
    return grid


def generate_checkerboard_fractal(size, depth=3):
    """
    Genera un fractal de tablero de ajedrez recursivo.
    Cada cuadrado se subdivide en un patrón de tablero de ajedrez.
    
    Args:
        size: Tamaño de la cuadrícula (potencia de 2)
        depth: Profundidad de recursión
    
    Returns:
        Lista 2D de booleanos representando el fractal
    """
    grid = [[False for _ in range(size)] for _ in range(size)]
    
    def fill_checkerboard(x, y, s, d, start_with):
        """Rellena un área con patrón de tablero"""
        if s <= 0 or d <= 0:
            return
        
        if s == 1:
            if 0 <= y < size and 0 <= x < size:
                grid[y][x] = start_with
            return
        
        half = s // 2
        if half == 0:
            half = 1
        
        # Patrón de tablero: alternar colores
        fill_checkerboard(x, y, half, d - 1, start_with)
        fill_checkerboard(x + half, y, half, d - 1, not start_with)
        fill_checkerboard(x, y + half, half, d - 1, not start_with)
        fill_checkerboard(x + half, y + half, half, d - 1, start_with)
    
    fill_checkerboard(0, 0, size, depth, True)
    return grid


def generate_cross_pattern(size):
    """
    Genera un patrón de cruces fractales.
    Crea cruces que se subdividen recursivamente.
    
    Args:
        size: Tamaño de la cuadrícula
    
    Returns:
        Lista 2D de booleanos representando el fractal
    """
    grid = [[False for _ in range(size)] for _ in range(size)]
    
    def draw_cross(x, y, s):
        """Dibuja una cruz centrada en la región dada"""
        if s < 3:
            return
        
        mid = s // 2
        center_x = x + mid
        center_y = y + mid
        
        # Línea horizontal
        for i in range(x, x + s):
            if 0 <= center_y < size and 0 <= i < size:
                grid[center_y][i] = True
        
        # Línea vertical
        for i in range(y, y + s):
            if 0 <= i < size and 0 <= center_x < size:
                grid[i][center_x] = True
        
        # Recursión en los 4 cuadrantes
        quarter = s // 2
        if quarter >= 3:
            draw_cross(x, y, quarter)
            draw_cross(x + quarter, y, quarter)
            draw_cross(x, y + quarter, quarter)
            draw_cross(x + quarter, y + quarter, quarter)
    
    draw_cross(0, 0, size)
    return grid


def generate_diamond_fractal(size):
    """
    Genera un fractal de diamantes recursivos.
    Crea patrones de diamante que se subdividen.
    
    Args:
        size: Tamaño de la cuadrícula
    
    Returns:
        Lista 2D de booleanos representando el fractal
    """
    grid = [[False for _ in range(size)] for _ in range(size)]
    
    def draw_diamond(cx, cy, radius):
        """Dibuja un diamante centrado en (cx, cy) con radio dado"""
        if radius < 1:
            return
        
        # Dibujar los 4 lados del diamante
        for i in range(-radius, radius + 1):
            offset = radius - abs(i)
            # Puntos superior e inferior
            y1 = cy + i
            for j in range(-offset, offset + 1):
                x = cx + j
                if 0 <= y1 < size and 0 <= x < size:
                    grid[y1][x] = True
        
        # Recursión en los 4 vértices del diamante
        new_radius = radius // 2
        if new_radius >= 2:
            draw_diamond(cx, cy - radius, new_radius)
            draw_diamond(cx, cy + radius, new_radius)
            draw_diamond(cx - radius, cy, new_radius)
            draw_diamond(cx + radius, cy, new_radius)
    
    center = size // 2
    draw_diamond(center, center, center - 1)
    return grid


# Diccionario de fractales disponibles
FRACTALS = {
    'sierpinski': generate_sierpinski_carpet,
    'binary_tree': generate_binary_tree,
    'checkerboard': generate_checkerboard_fractal,
    'cross': generate_cross_pattern,
    'diamond': generate_diamond_fractal
}