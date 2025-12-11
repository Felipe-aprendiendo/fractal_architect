"""
ui.py
Componentes de interfaz de usuario: botones, cuadrículas, pantallas.
Maneja el renderizado y la interacción visual del juego.
"""

import pygame
from config import *


class Button:
    """
    Botón clickeable con detección de hover y click.
    
    Attributes:
        rect: Rectángulo de Pygame que define posición y tamaño
        text: Texto mostrado en el botón
        font: Fuente de Pygame para el texto
        color: Color normal del botón
        hover_color: Color cuando el mouse está encima
        text_color: Color del texto
    """
    
    def __init__(self, x, y, width, height, text, font_size=FONT_BUTTON):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = pygame.font.Font(None, font_size)
        self.color = COLOR_BUTTON
        self.hover_color = COLOR_BUTTON_HOVER
        self.text_color = COLOR_BUTTON_TEXT
        self.is_hovered = False
    
    def draw(self, screen):
        """Dibuja el botón en la pantalla"""
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, COLOR_TEXT, self.rect, 2)  # Borde
        
        # Dibujar texto centrado
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
    
    def update(self, mouse_pos):
        """Actualiza el estado de hover del botón"""
        self.is_hovered = self.rect.collidepoint(mouse_pos)
    
    def is_clicked(self, mouse_pos, mouse_pressed):
        """Verifica si el botón fue clickeado"""
        return self.rect.collidepoint(mouse_pos) and mouse_pressed[0]


class Grid:
    """
    Cuadrícula interactiva para el juego.
    Puede ser interactiva (jugador) o de solo lectura (objetivo).
    
    Attributes:
        x, y: Posición en pantalla
        size: Tamaño en píxeles
        grid_size: Número de celdas por lado (NxN)
        cell_size: Tamaño de cada celda en píxeles
        data: Matriz 2D de booleanos (estado de cada celda)
        interactive: Si permite clicks del usuario
        show_grid_lines: Si muestra líneas de la cuadrícula
    """
    
    def __init__(self, x, y, size, grid_size, interactive=True):
        self.x = x
        self.y = y
        self.size = size
        self.grid_size = grid_size
        self.cell_size = size // grid_size
        self.interactive = interactive
        self.show_grid_lines = True
        
        # Inicializar cuadrícula vacía
        self.data = [[False for _ in range(grid_size)] for _ in range(grid_size)]
    
    def draw(self, screen, is_target=False):
        """
        Dibuja la cuadrícula en la pantalla.
        
        Args:
            screen: Surface de Pygame
            is_target: Si es la cuadrícula objetivo (usa colores diferentes)
        """
        active_color = COLOR_TARGET_ACTIVE if is_target else COLOR_CELL_ACTIVE
        inactive_color = COLOR_CELL_INACTIVE
        
        # Dibujar celdas
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                cell_x = self.x + j * self.cell_size
                cell_y = self.y + i * self.cell_size
                
                color = active_color if self.data[i][j] else inactive_color
                
                pygame.draw.rect(
                    screen, 
                    color, 
                    (cell_x, cell_y, self.cell_size, self.cell_size)
                )
                
                # Dibujar líneas de la cuadrícula
                if self.show_grid_lines:
                    pygame.draw.rect(
                        screen, 
                        COLOR_GRID_LINE, 
                        (cell_x, cell_y, self.cell_size, self.cell_size), 
                        1
                    )
    
    def handle_click(self, mouse_pos):
        """
        Maneja el click del usuario en la cuadrícula.
        Alterna el estado de la celda clickeada.
        
        Args:
            mouse_pos: Tupla (x, y) con la posición del mouse
        
        Returns:
            bool: True si se clickeó dentro de la cuadrícula
        """
        if not self.interactive:
            return False
        
        mx, my = mouse_pos
        
        # Verificar si el click está dentro de la cuadrícula
        if (self.x <= mx < self.x + self.size and 
            self.y <= my < self.y + self.size):
            
            # Calcular qué celda fue clickeada
            col = (mx - self.x) // self.cell_size
            row = (my - self.y) // self.cell_size
            
            # Asegurar que está dentro de los límites
            if 0 <= row < self.grid_size and 0 <= col < self.grid_size:
                # Alternar estado de la celda
                self.data[row][col] = not self.data[row][col]
                return True
        
        return False
    
    def set_data(self, new_data):
        """Establece los datos de la cuadrícula desde una matriz externa"""
        if len(new_data) == self.grid_size and len(new_data[0]) == self.grid_size:
            self.data = [row[:] for row in new_data]  # Copia profunda
    
    def clear(self):
        """Limpia todas las celdas de la cuadrícula"""
        self.data = [[False for _ in range(self.grid_size)] for _ in range(self.grid_size)]
    
    def get_data(self):
        """Retorna una copia de los datos de la cuadrícula"""
        return [row[:] for row in self.data]


def draw_text(screen, text, x, y, font_size=FONT_SMALL, color=COLOR_TEXT, center=False):
    """
    Dibuja texto en la pantalla.
    
    Args:
        screen: Surface de Pygame
        text: Texto a dibujar
        x, y: Posición
        font_size: Tamaño de la fuente
        color: Color del texto
        center: Si True, centra el texto en (x, y)
    """
    font = pygame.font.Font(None, font_size)
    text_surface = font.render(text, True, color)
    
    if center:
        text_rect = text_surface.get_rect(center=(x, y))
        screen.blit(text_surface, text_rect)
    else:
        screen.blit(text_surface, (x, y))


def draw_multiline_text(screen, text, x, y, font_size=FONT_SMALL, color=COLOR_TEXT, line_spacing=5):
    """
    Dibuja texto de múltiples líneas.
    
    Args:
        screen: Surface de Pygame
        text: Texto con saltos de línea (\n)
        x, y: Posición inicial
        font_size: Tamaño de la fuente
        color: Color del texto
        line_spacing: Espaciado entre líneas
    """
    font = pygame.font.Font(None, font_size)
    lines = text.split('\n')
    
    current_y = y
    for line in lines:
        text_surface = font.render(line, True, color)
        screen.blit(text_surface, (x, current_y))
        current_y += text_surface.get_height() + line_spacing


def draw_progress_bar(screen, x, y, width, height, percentage, color=COLOR_SUCCESS):
    """
    Dibuja una barra de progreso.
    
    Args:
        screen: Surface de Pygame
        x, y: Posición
        width, height: Dimensiones de la barra
        percentage: Porcentaje de llenado (0-100)
        color: Color de la barra llena
    """
    # Borde
    pygame.draw.rect(screen, COLOR_TEXT, (x, y, width, height), 2)
    
    # Relleno
    fill_width = int((percentage / 100) * (width - 4))
    if fill_width > 0:
        pygame.draw.rect(screen, color, (x + 2, y + 2, fill_width, height - 4))