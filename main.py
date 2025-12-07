import pygame
import random

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
CELL_SIZE = 20

game_state = "In menu"

class Button:
    def __init__(self, x, y, image):
        self.width = image.get_width()
        self.height = image.get_height()
        self.image = pygame.transform.scale(image, (int(self.width * 2), int(self.height * 2)))
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.clicked = False

    def draw(self):
        action = False

        position = pygame.mouse.get_pos()
        if self.rect.collidepoint(position):
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                self.clicked = True
                action = True
        
        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False

        screen.blit(self.image, (self.rect.x, self.rect.y))
        pygame.draw.rect(screen, "white", self.rect, 4)

        return action
    

play_button_surface = pygame.image.load("Resources/Buttons/play_button.png")
quit_button_surface = pygame.image.load("Resources/Buttons/quit_button.png")
retry_button_surface = pygame.image.load("Resources/Buttons/retry_button.png")

play_button = Button(SCREEN_WIDTH / 2, 90, play_button_surface)
quit_button = Button(SCREEN_WIDTH / 2, 240, quit_button_surface)
retry_button = Button(SCREEN_WIDTH / 2, 90, retry_button_surface)

score_font = pygame.font.Font(None, 40)
high_score_font = pygame.font.Font(None, 80)

score = 0

high_score = 0

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Snake")

def render_grid():
    for row in range(0, SCREEN_HEIGHT, CELL_SIZE):
        for column in range(0, SCREEN_WIDTH, CELL_SIZE):
            grid_rect = pygame.Rect(column, row, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(screen, (40, 40, 40), grid_rect, 1)

class Snake:
    def __init__(self):
        self.body = [(100, 100), (100 - CELL_SIZE, 100), (100 - CELL_SIZE - CELL_SIZE, 100)]
        self.direction = (CELL_SIZE, 0)

    def draw(self):
        for segment in self.body:
            snake_rect = pygame.Rect(segment[0], segment[1], CELL_SIZE - 2, CELL_SIZE - 2)
            pygame.draw.rect(screen, "green", snake_rect)

    def update(self):
        # Move the snake
        self.head_x, self.head_y = self.body[0]
        self.dir_x, self.dir_y = self.direction
        new_head = (self.head_x + self.dir_x, self.head_y + self.dir_y)

        self.body.insert(0, new_head)

        self.body.pop()

        self.grow()

        self.check_for_walls()

        self.check_for_self_eating()

    def grow(self):
        global score
        if self.body[0] == food.position:
            self.body.append(self.body[-1])
            food.spawn()
            score += 1

    def check_for_walls(self):
        global game_state
        if self.head_x > SCREEN_WIDTH:
            game_state = "In Game Over"
        elif self.head_x < 0:
            game_state = "In Game Over"
        elif self.head_y > SCREEN_HEIGHT:
            game_state = "In Game Over"
        elif self.head_y < 0:
            game_state = "In Game Over"

    def check_for_self_eating(self):
        global game_state
        if self.body[0] in self.body[1:]:
            game_state = "In Game Over"

class Food:
    def __init__(self):
        self.spawn()

    def spawn(self):
        self.x = random.randrange(0, SCREEN_WIDTH // CELL_SIZE)
        self.y = random.randrange(0, SCREEN_HEIGHT // CELL_SIZE)
        self.position = (self.x * CELL_SIZE, self.y * CELL_SIZE)

    def draw(self):
        food_rect = pygame.Rect(self.position[0], self.position[1], CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, "red", food_rect)

def update_game():
    get_highscore()
    set_highscore()

def get_highscore():
    global score, high_score
    if score > high_score:
        high_score = score
        with open("records.txt", "w") as w:
            w.write(str(high_score))

def set_highscore():
    global high_score
    try:
        with open("records.txt", "r") as r:
            high_score = int(r.read())
    except FileNotFoundError:
        high_score = 0

snake = Snake()
food = Food()

clock = pygame.time.Clock()

snake_update = pygame.USEREVENT
pygame.time.set_timer(snake_update, 200)

running = True
while running:
    score_surface = score_font.render(f"Score: {str(score)}", 1, "white")
    update_game()
    if game_state == "In game":
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == snake_update:
                snake.update()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and snake.direction != (CELL_SIZE, 0):
                    snake.direction = (-CELL_SIZE, 0)
                if event.key == pygame.K_RIGHT and snake.direction != (-CELL_SIZE, 0):
                    snake.direction = (CELL_SIZE, 0)
                if event.key == pygame.K_DOWN and snake.direction != (0, -CELL_SIZE):
                    snake.direction = (0, CELL_SIZE)
                if event.key == pygame.K_UP and snake.direction != (0, CELL_SIZE):
                    snake.direction = (0, -CELL_SIZE)
        
        screen.fill("black")
        food.draw()
        render_grid()
        snake.draw()
        screen.blit(score_surface, (5, 5, 40, 40))
        pygame.display.update()
        clock.tick(60)
    
    if game_state == "In menu":
        highscore_surface = high_score_font.render(f"High: {str(high_score)}", 1, "white")
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill("black")
        render_grid()
        screen.blit(highscore_surface, (SCREEN_WIDTH / 2.5, SCREEN_HEIGHT - 60))
        if play_button.draw():
            game_state = "In game"
        if quit_button.draw():
            running = False
        
        pygame.display.update()

    if game_state == "In Game Over":
        highscore_surface = high_score_font.render(f"High: {str(high_score)}", 1, "white")
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill("black")
        render_grid()
        score_surface = high_score_font.render(f"Score: {str(score)}", 1, "white")
        if retry_button.draw():
            game_state = "In game"
            snake = Snake()
            food = Food()
            score = 0
        if quit_button.draw():
            running = False
        screen.blit(score_surface, (SCREEN_WIDTH / 2.5, SCREEN_HEIGHT - 120))
        screen.blit(highscore_surface, (SCREEN_WIDTH / 2.5, SCREEN_HEIGHT - 60))
        pygame.display.update()

pygame.quit()