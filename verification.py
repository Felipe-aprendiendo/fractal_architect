"""
verification.py
Sistema de verificación de soluciones.
Compara la cuadrícula del jugador con la cuadrícula objetivo.
"""

def verify_solution(player_grid, target_grid):
    """
    Verifica si la cuadrícula del jugador coincide con el objetivo.
    
    Args:
        player_grid: Matriz 2D con el intento del jugador
        target_grid: Matriz 2D con la solución correcta
    
    Returns:
        Tuple (bool, int, int): (es_correcto, celdas_correctas, total_celdas)
    """
    if len(player_grid) != len(target_grid):
        return False, 0, 0
    
    if len(player_grid) == 0:
        return True, 0, 0
    
    if len(player_grid[0]) != len(target_grid[0]):
        return False, 0, 0
    
    rows = len(player_grid)
    cols = len(player_grid[0])
    total_cells = rows * cols
    correct_cells = 0
    
    # Comparar celda por celda
    for i in range(rows):
        for j in range(cols):
            if player_grid[i][j] == target_grid[i][j]:
                correct_cells += 1
    
    is_correct = (correct_cells == total_cells)
    
    return is_correct, correct_cells, total_cells


def calculate_accuracy(player_grid, target_grid):
    """
    Calcula el porcentaje de precisión del jugador.
    
    Args:
        player_grid: Matriz 2D con el intento del jugador
        target_grid: Matriz 2D con la solución correcta
    
    Returns:
        float: Porcentaje de precisión (0.0 a 100.0)
    """
    _, correct, total = verify_solution(player_grid, target_grid)
    
    if total == 0:
        return 0.0
    
    return (correct / total) * 100.0


def get_differences(player_grid, target_grid):
    """
    Identifica las celdas que difieren entre ambas cuadrículas.
    
    Args:
        player_grid: Matriz 2D con el intento del jugador
        target_grid: Matriz 2D con la solución correcta
    
    Returns:
        Lista de tuplas (row, col) con las posiciones diferentes
    """
    differences = []
    
    if len(player_grid) != len(target_grid):
        return differences
    
    if len(player_grid) == 0:
        return differences
    
    rows = len(player_grid)
    cols = len(player_grid[0]) if rows > 0 else 0
    
    for i in range(rows):
        for j in range(cols):
            if player_grid[i][j] != target_grid[i][j]:
                differences.append((i, j))
    
    return differences