import pygame
import random
from enum import Enum
from collections import namedtuple

pygame.init()

class Direction(Enum):
    RIGHT = 1
    LEFT = 2
    UP = 3
    DOWN = 4

Point = namedtuple('Point', 'x, y')

# --- CONFIGURACIÓN DE ESTÉTICA ---
BLOCK_SIZE = 40  # ¡Doble de grande! (Antes era 20)
SPEED = 8      

# Paleta de Colores "Flat Design"
WHITE = (240, 240, 240)
# Un gris oscuro elegante para el fondo (tipo editor de código)
BG_COLOR = (25, 25, 25) 
# Rojo suave para la comida
RED_FOOD = (231, 76, 60) 
# Verde vibrante para el borde de la serpiente
GREEN_OUTER = (46, 204, 113) 
# Verde más claro para el centro (da efecto 3D)
GREEN_INNER = (100, 220, 140) 

font_style = pygame.font.SysFont('arial', 30, bold=True)

class SnakeGame:
    
    # Aumentamos la resolución por defecto a 960x720 para que quepa bien
    def __init__(self, w=960, h=720):
        self.w = w
        self.h = h
        self.display = pygame.display.set_mode((self.w, self.h))
        pygame.display.set_caption('Snake AI - Modo Diseño')
        self.clock = pygame.time.Clock()
        
        self.direction = Direction.RIGHT
        self.head = Point(self.w/2, self.h/2)
        
        self.snake = [self.head, 
                      Point(self.head.x - BLOCK_SIZE, self.head.y),
                      Point(self.head.x - (2*BLOCK_SIZE), self.head.y)]
        
        self.score = 0
        self.food = None
        self._place_food()
        
    def _place_food(self):
        x = random.randint(0, (self.w-BLOCK_SIZE )//BLOCK_SIZE )*BLOCK_SIZE 
        y = random.randint(0, (self.h-BLOCK_SIZE )//BLOCK_SIZE )*BLOCK_SIZE
        self.food = Point(x, y)
        if self.food in self.snake:
            self._place_food()
        
    def play_step(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and self.direction != Direction.RIGHT:
                    self.direction = Direction.LEFT
                elif event.key == pygame.K_RIGHT and self.direction != Direction.LEFT:
                    self.direction = Direction.RIGHT
                elif event.key == pygame.K_UP and self.direction != Direction.DOWN:
                    self.direction = Direction.UP
                elif event.key == pygame.K_DOWN and self.direction != Direction.UP:
                    self.direction = Direction.DOWN
        
        self._move(self.direction)
        self.snake.insert(0, self.head)
        
        game_over = False
        if self._is_collision():
            game_over = True
            return game_over, self.score
            
        if self.head == self.food:
            self.score += 1
            self._place_food()
        else:
            self.snake.pop()
        
        self._update_ui()
        self.clock.tick(SPEED)
        return game_over, self.score
    
    def _is_collision(self):
        if self.head.x > self.w - BLOCK_SIZE or self.head.x < 0 or self.head.y > self.h - BLOCK_SIZE or self.head.y < 0:
            return True
        if self.head in self.snake[1:]:
            return True
        return False
        
    def _update_ui(self):
        # 1. Fondo limpio
        self.display.fill(BG_COLOR)
        
        # 2. Dibujar la Serpiente con efecto "Biselado"
        for pt in self.snake:
            # Rectángulo exterior (borde)
            pygame.draw.rect(self.display, GREEN_OUTER, pygame.Rect(pt.x, pt.y, BLOCK_SIZE, BLOCK_SIZE))
            # Rectángulo interior (centro) - más pequeño y centrado
            inner_size = BLOCK_SIZE * 0.6  # 60% del tamaño
            center_offset = (BLOCK_SIZE - inner_size) / 2
            pygame.draw.rect(self.display, GREEN_INNER, pygame.Rect(pt.x + center_offset, pt.y + center_offset, inner_size, inner_size))
            
        # 3. Dibujar la comida como un Círculo (Manzana)
        center_x = self.food.x + (BLOCK_SIZE // 2)
        center_y = self.food.y + (BLOCK_SIZE // 2)
        radius = BLOCK_SIZE // 2.5
        pygame.draw.circle(self.display, RED_FOOD, (center_x, center_y), radius)
        
        # 4. Score más legible
        text = font_style.render("Score: " + str(self.score), True, WHITE)
        self.display.blit(text, [10, 10]) # Un poco de margen
        pygame.display.flip()
        
    def _move(self, direction):
        x = self.head.x
        y = self.head.y
        if direction == Direction.RIGHT:
            x += BLOCK_SIZE
        elif direction == Direction.LEFT:
            x -= BLOCK_SIZE
        elif direction == Direction.DOWN:
            y += BLOCK_SIZE
        elif direction == Direction.UP:
            y -= BLOCK_SIZE
        self.head = Point(x, y)

if __name__ == '__main__':
    game = SnakeGame()
    while True:
        game_over, score = game.play_step()
        if game_over == True:
            break
    print('Puntuación final', score)
    pygame.quit()