"""
main.py
Motor principal del juego Fractal Architect.
Maneja el bucle principal, las pantallas y la lógica del juego.
"""

import pygame
import sys
import traceback

# Intentar importar módulos del juego
try:
    from config import *
    from ui import Button, Grid, draw_text, draw_multiline_text, draw_progress_bar
    from levels import get_level, get_total_levels
    from fractals import FRACTALS
    from verification import verify_solution, calculate_accuracy
except ImportError as e:
    print(f"ERROR: No se pudo importar un módulo necesario: {e}")
    print("Asegúrate de que todos los archivos .py están en la misma carpeta.")
    input("Presiona Enter para salir...")
    sys.exit(1)


class Game:
    """
    Clase principal del juego que maneja estados, pantallas y lógica.
    
    Estados del juego:
    - MENU: Pantalla de inicio
    - LEVEL_SELECT: Selector de niveles
    - PLAYING: Jugando un nivel
    - VICTORY: Nivel completado
    - COMPLETE: Todos los niveles completados
    """
    
    def __init__(self):
        try:
            pygame.init()
            self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
            pygame.display.set_caption("Fractal Architect")
            self.clock = pygame.time.Clock()
            self.running = True
            
            # Estados del juego
            self.state = "MENU"
            self.current_level = None
            self.completed_levels = set()
            
            # Cuadrículas de juego
            self.player_grid = None
            self.target_grid = None
            
            # Inicializar componentes
            self.init_menu()
            self.init_level_select()
            
            print("Juego inicializado correctamente")
            print(f"Resolución: {SCREEN_WIDTH}x{SCREEN_HEIGHT}")
            print(f"Total de niveles: {get_total_levels()}")
            
        except Exception as e:
            print(f"ERROR al inicializar el juego: {e}")
            traceback.print_exc()
            input("Presiona Enter para salir...")
            sys.exit(1)
    
    def init_menu(self):
        """Inicializa botones de la pantalla de menú"""
        center_x = SCREEN_WIDTH // 2
        self.menu_buttons = {
            'play': Button(
                center_x - BUTTON_WIDTH // 2,
                300,
                BUTTON_WIDTH,
                BUTTON_HEIGHT,
                "Jugar"
            ),
            'quit': Button(
                center_x - BUTTON_WIDTH // 2,
                380,
                BUTTON_WIDTH,
                BUTTON_HEIGHT,
                "Salir"
            )
        }
    
    def init_level_select(self):
        """Inicializa botones del selector de niveles"""
        self.level_buttons = []
        start_x = SCREEN_WIDTH // 2 - (BUTTON_WIDTH + BUTTON_MARGIN) * 2.5
        start_y = 200
        
        for i in range(get_total_levels()):
            col = i % 3
            row = i // 3
            x = start_x + col * (BUTTON_WIDTH + BUTTON_MARGIN)
            y = start_y + row * (BUTTON_HEIGHT + BUTTON_MARGIN)
            
            button = Button(x, y, BUTTON_WIDTH, BUTTON_HEIGHT, f"Nivel {i + 1}")
            self.level_buttons.append(button)
        
        # Botón de regreso
        self.back_button = Button(
            50, SCREEN_HEIGHT - 100, 150, BUTTON_HEIGHT, "Volver"
        )
    
    def init_playing(self, level_number):
        """
        Inicializa un nivel para jugar.
        
        Args:
            level_number: Número del nivel a inicializar
        """
        try:
            self.current_level = get_level(level_number)
            
            if self.current_level is None:
                print(f"ERROR: Nivel {level_number} no encontrado")
                self.state = "LEVEL_SELECT"
                return
            
            print(f"Cargando nivel {level_number}: {self.current_level.name}")
            
            # Crear cuadrículas
            grid_size = self.current_level.grid_size
            self.player_grid = Grid(
                GRID_POSITION_X, 
                GRID_POSITION_Y, 
                GRID_SIZE, 
                grid_size, 
                interactive=True
            )
            
            self.target_grid = Grid(
                TARGET_POSITION_X, 
                TARGET_POSITION_Y, 
                GRID_SIZE, 
                grid_size, 
                interactive=False
            )
            
            # Generar el fractal objetivo
            fractal_type = self.current_level.fractal_type
            params = self.current_level.params
            
            if fractal_type in FRACTALS:
                generator = FRACTALS[fractal_type]
                target_data = generator(grid_size, **params)
                self.target_grid.set_data(target_data)
                print(f"Fractal '{fractal_type}' generado correctamente")
            else:
                print(f"ERROR: Tipo de fractal '{fractal_type}' no encontrado")
            
            # Botones de juego
            self.verify_button = Button(
                SCREEN_WIDTH // 2 - BUTTON_WIDTH // 2,
                SCREEN_HEIGHT - 150,
                BUTTON_WIDTH,
                BUTTON_HEIGHT,
                "Verificar"
            )
            
            self.clear_button = Button(
                50,
                SCREEN_HEIGHT - 150,
                150,
                BUTTON_HEIGHT,
                "Limpiar"
            )
            
            self.back_button_game = Button(
                SCREEN_WIDTH - 200,
                SCREEN_HEIGHT - 150,
                150,
                BUTTON_HEIGHT,
                "Volver"
            )
            
            self.state = "PLAYING"
            
        except Exception as e:
            print(f"ERROR al inicializar nivel: {e}")
            traceback.print_exc()
            self.state = "LEVEL_SELECT"
    
    def run(self):
        """Bucle principal del juego"""
        try:
            print("Iniciando bucle principal del juego...")
            while self.running:
                self.handle_events()
                self.update()
                self.render()
                self.clock.tick(FPS)
        except Exception as e:
            print(f"ERROR en el bucle principal: {e}")
            traceback.print_exc()
            input("Presiona Enter para salir...")
        finally:
            pygame.quit()
            sys.exit()
    
    def handle_events(self):
        """Maneja eventos de Pygame (teclado, mouse, etc.)"""
        mouse_pos = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Click izquierdo
                    self.handle_click(mouse_pos)
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    # ESC para volver o salir
                    if self.state == "PLAYING":
                        self.state = "LEVEL_SELECT"
                    elif self.state == "LEVEL_SELECT":
                        self.state = "MENU"
                    elif self.state == "MENU":
                        self.running = False
    
    def handle_click(self, mouse_pos):
        """
        Maneja clicks del mouse según el estado actual.
        
        Args:
            mouse_pos: Tupla (x, y) con la posición del click
        """
        if self.state == "MENU":
            if self.menu_buttons['play'].is_clicked(mouse_pos, pygame.mouse.get_pressed()):
                self.state = "LEVEL_SELECT"
            elif self.menu_buttons['quit'].is_clicked(mouse_pos, pygame.mouse.get_pressed()):
                self.running = False
        
        elif self.state == "LEVEL_SELECT":
            for i, button in enumerate(self.level_buttons):
                if button.is_clicked(mouse_pos, pygame.mouse.get_pressed()):
                    self.init_playing(i + 1)
                    break
            
            if self.back_button.is_clicked(mouse_pos, pygame.mouse.get_pressed()):
                self.state = "MENU"
        
        elif self.state == "PLAYING":
            # Click en cuadrícula del jugador
            self.player_grid.handle_click(mouse_pos)
            
            # Botones
            if self.verify_button.is_clicked(mouse_pos, pygame.mouse.get_pressed()):
                self.verify_level()
            
            if self.clear_button.is_clicked(mouse_pos, pygame.mouse.get_pressed()):
                self.player_grid.clear()
            
            if self.back_button_game.is_clicked(mouse_pos, pygame.mouse.get_pressed()):
                self.state = "LEVEL_SELECT"
        
        elif self.state == "VICTORY":
            if self.continue_button.is_clicked(mouse_pos, pygame.mouse.get_pressed()):
                # Ir al siguiente nivel o volver al selector
                next_level = self.current_level.number + 1
                if next_level <= get_total_levels():
                    self.init_playing(next_level)
                else:
                    self.state = "COMPLETE"
            
            if self.back_button_victory.is_clicked(mouse_pos, pygame.mouse.get_pressed()):
                self.state = "LEVEL_SELECT"
        
        elif self.state == "COMPLETE":
            if self.menu_button.is_clicked(mouse_pos, pygame.mouse.get_pressed()):
                self.state = "MENU"
    
    def update(self):
        """Actualiza la lógica del juego"""
        mouse_pos = pygame.mouse.get_pos()
        
        # Actualizar hover de botones según el estado
        if self.state == "MENU":
            for button in self.menu_buttons.values():
                button.update(mouse_pos)
        
        elif self.state == "LEVEL_SELECT":
            for button in self.level_buttons:
                button.update(mouse_pos)
            self.back_button.update(mouse_pos)
        
        elif self.state == "PLAYING":
            self.verify_button.update(mouse_pos)
            self.clear_button.update(mouse_pos)
            self.back_button_game.update(mouse_pos)
        
        elif self.state == "VICTORY":
            self.continue_button.update(mouse_pos)
            self.back_button_victory.update(mouse_pos)
        
        elif self.state == "COMPLETE":
            self.menu_button.update(mouse_pos)
    
    def verify_level(self):
        """Verifica si el jugador resolvió correctamente el nivel"""
        is_correct, correct_cells, total_cells = verify_solution(
            self.player_grid.get_data(),
            self.target_grid.get_data()
        )
        
        print(f"Verificación: {correct_cells}/{total_cells} celdas correctas")
        
        if is_correct:
            print(f"¡Nivel {self.current_level.number} completado!")
            self.completed_levels.add(self.current_level.number)
            self.state = "VICTORY"
            
            # Inicializar botones de victoria
            center_x = SCREEN_WIDTH // 2
            self.continue_button = Button(
                center_x - BUTTON_WIDTH // 2,
                400,
                BUTTON_WIDTH,
                BUTTON_HEIGHT,
                "Continuar"
            )
            
            self.back_button_victory = Button(
                center_x - BUTTON_WIDTH // 2,
                480,
                BUTTON_WIDTH,
                BUTTON_HEIGHT,
                "Selector de Niveles"
            )
        else:
            accuracy = (correct_cells / total_cells) * 100
            print(f"Precisión: {accuracy:.1f}% - Intenta de nuevo")
    
    def render(self):
        """Renderiza la pantalla según el estado actual"""
        self.screen.fill(COLOR_BACKGROUND)
        
        if self.state == "MENU":
            self.render_menu()
        elif self.state == "LEVEL_SELECT":
            self.render_level_select()
        elif self.state == "PLAYING":
            self.render_playing()
        elif self.state == "VICTORY":
            self.render_victory()
        elif self.state == "COMPLETE":
            self.render_complete()
        
        pygame.display.flip()
    
    def render_menu(self):
        """Renderiza la pantalla de menú principal"""
        draw_text(
            self.screen, 
            "FRACTAL ARCHITECT", 
            SCREEN_WIDTH // 2, 
            150, 
            FONT_TITLE, 
            COLOR_TEXT, 
            center=True
        )
        
        draw_text(
            self.screen,
            "Construye estructuras fractales siguiendo patrones matematicos",
            SCREEN_WIDTH // 2,
            220,
            FONT_SMALL,
            COLOR_TEXT,
            center=True
        )
        
        for button in self.menu_buttons.values():
            button.draw(self.screen)
    
    def render_level_select(self):
        """Renderiza el selector de niveles"""
        draw_text(
            self.screen,
            "SELECTOR DE NIVELES",
            SCREEN_WIDTH // 2,
            100,
            FONT_SUBTITLE,
            COLOR_TEXT,
            center=True
        )
        
        for i, button in enumerate(self.level_buttons):
            button.draw(self.screen)
            
            # Marcar niveles completados
            if (i + 1) in self.completed_levels:
                # Dibujar checkmark
                check_x = button.rect.right - 30
                check_y = button.rect.top + 15
                draw_text(self.screen, "OK", check_x, check_y, FONT_SMALL, COLOR_SUCCESS)
        
        self.back_button.draw(self.screen)
    
    def render_playing(self):
        """Renderiza la pantalla de juego"""
        # Título del nivel
        draw_text(
            self.screen,
            self.current_level.get_title(),
            SCREEN_WIDTH // 2,
            30,
            FONT_SUBTITLE,
            COLOR_TEXT,
            center=True
        )
        
        # Descripción
        draw_multiline_text(
            self.screen,
            self.current_level.description,
            SCREEN_WIDTH // 2 - 300,
            70,
            FONT_SMALL,
            COLOR_TEXT
        )
        
        # Labels de las cuadrículas
        draw_text(
            self.screen,
            "Tu Solucion",
            GRID_POSITION_X + GRID_SIZE // 2,
            GRID_POSITION_Y - 30,
            FONT_SMALL,
            COLOR_TEXT,
            center=True
        )
        
        draw_text(
            self.screen,
            "Objetivo",
            TARGET_POSITION_X + GRID_SIZE // 2,
            TARGET_POSITION_Y - 30,
            FONT_SMALL,
            COLOR_TARGET_ACTIVE,
            center=True
        )
        
        # Dibujar cuadrículas
        self.player_grid.draw(self.screen, is_target=False)
        self.target_grid.draw(self.screen, is_target=True)
        
        # Barra de progreso
        accuracy = calculate_accuracy(
            self.player_grid.get_data(),
            self.target_grid.get_data()
        )
        
        bar_x = SCREEN_WIDTH // 2 - 200
        bar_y = SCREEN_HEIGHT - 200
        draw_text(
            self.screen,
            f"Precision: {accuracy:.1f}%",
            bar_x,
            bar_y - 25,
            FONT_SMALL,
            COLOR_TEXT
        )
        draw_progress_bar(self.screen, bar_x, bar_y, 400, 20, accuracy)
        
        # Botones
        self.verify_button.draw(self.screen)
        self.clear_button.draw(self.screen)
        self.back_button_game.draw(self.screen)
    
    def render_victory(self):
        """Renderiza la pantalla de victoria"""
        draw_text(
            self.screen,
            "NIVEL COMPLETADO!",
            SCREEN_WIDTH // 2,
            200,
            FONT_TITLE,
            COLOR_SUCCESS,
            center=True
        )
        
        draw_text(
            self.screen,
            f"Has completado: {self.current_level.get_title()}",
            SCREEN_WIDTH // 2,
            300,
            FONT_SMALL,
            COLOR_TEXT,
            center=True
        )
        
        self.continue_button.draw(self.screen)
        self.back_button_victory.draw(self.screen)
    
    def render_complete(self):
        """Renderiza la pantalla de juego completo"""
        draw_text(
            self.screen,
            "FELICITACIONES!",
            SCREEN_WIDTH // 2,
            200,
            FONT_TITLE,
            COLOR_SUCCESS,
            center=True
        )
        
        draw_text(
            self.screen,
            "Has completado todos los niveles de Fractal Architect",
            SCREEN_WIDTH // 2,
            300,
            FONT_SMALL,
            COLOR_TEXT,
            center=True
        )
        
        # Inicializar botón si no existe
        if not hasattr(self, 'menu_button'):
            self.menu_button = Button(
                SCREEN_WIDTH // 2 - BUTTON_WIDTH // 2,
                400,
                BUTTON_WIDTH,
                BUTTON_HEIGHT,
                "Menu Principal"
            )
        
        self.menu_button.draw(self.screen)


def main():
    """Función principal para iniciar el juego"""
    print("=" * 50)
    print("FRACTAL ARCHITECT")
    print("=" * 50)
    
    try:
        game = Game()
        game.run()
    except Exception as e:
        print(f"\nERROR CRÍTICO: {e}")
        traceback.print_exc()
        input("\nPresiona Enter para salir...")


if __name__ == "__main__":
    main()