import pygame
import sys
import random

# 1. SETUP
pygame.init()
WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('The Multiplayer Ping-Pong game')

# Colors
WHITE = (240, 240, 240)
DARK_TEAL = (0, 64, 80)
RED = (255, 60, 60)
BLUE = (60, 60, 255)
YELLOW = (255, 230, 0)

# 2. GAME VARIABLES
P_W, P_H = 15, 90
BALL_SIZE = 15
START_SPEED = 4

game_state = "MENU"
game_mode = 1

left_y, right_y = HEIGHT//2, HEIGHT//2
ball_x, ball_y, ball_dx, ball_dy = 0, 0, 0, 0
left_lives, right_lives = 3, 3

font = pygame.font.SysFont("arial", 25, bold=True)
menu_font = pygame.font.SysFont("arial", 45, bold=True)

def reset_game():
    global left_lives, right_lives, game_state
    left_lives, right_lives = 3, 3
    game_state = "PLAYING"
    reset_ball()
    
def reset_ball():
    global ball_x, ball_y, ball_dx, ball_dy, left_y, right_y
    ball_x, ball_y = WIDTH // 2, HEIGHT // 2
    left_y = right_y = HEIGHT // 2 - P_H // 2
    ball_dx = START_SPEED * random.choice([1, -1])
    ball_dy = START_SPEED * random.choice([1, -1])
    
# 3. MASTER LOOP
clock = pygame.time.Clock()

while True:
    screen.fill(DARK_TEAL) # Now correctly indented
    
    # --- EVENT HANDLING ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
        if event.type == pygame.KEYDOWN:
            if game_state == "MENU":
                if event.key == pygame.K_1:
                    game_mode = 1
                if event.key == pygame.K_2:
                    game_mode = 2
                if event.key == pygame.K_SPACE:
                    reset_game()
            elif game_state == "WINNER" and event.key == pygame.K_SPACE:
                game_state = "MENU"
        
    # --- DRAWING & LOGIC ---
    if game_state == "MENU":
        screen.blit(menu_font.render("Ping-Pong Game", True, YELLOW), (280, 80))
        screen.blit(font.render("Press 1: Single-player", True, RED if game_mode==1 else WHITE), (260, 200))
        screen.blit(font.render("Press 2: For Multiplayer", True, BLUE if game_mode==2 else WHITE), (260, 250))
        screen.blit(font.render("Press SPACE To Start", True, YELLOW), (270, 380))
            
    elif game_state == "PLAYING":
        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_w] and left_y > 0: left_y -= 7
        if keys[pygame.K_s] and left_y < HEIGHT - P_H: left_y += 7
               
        if game_mode == 2:
            if keys[pygame.K_UP] and right_y > 0: right_y -= 7
            if keys[pygame.K_DOWN] and right_y < HEIGHT - P_H: right_y += 7
        else:
            if right_y + P_H/2 < ball_y: right_y += 5.5
            if right_y + P_H/2 > ball_y: right_y -= 5.5
                  
        ball_x += ball_dx
        ball_y += ball_dy
        
        if ball_y <= 0 or ball_y >= HEIGHT - BALL_SIZE:
            ball_dy *= -1
        
        l_rect = pygame.Rect(20, left_y, P_W, P_H)
        r_rect = pygame.Rect(WIDTH - 20 - P_W, right_y, P_W, P_H)
        b_rect = pygame.Rect(ball_x, ball_y, BALL_SIZE, BALL_SIZE)
        
        if b_rect.colliderect(l_rect) or b_rect.colliderect(r_rect):
            ball_dx *= -1.06 
            ball_dy += random.uniform(-1, 1)
            
        if ball_x < 0 :
           left_lives -= 1
           reset_ball()
        if ball_x > WIDTH:
           right_lives -= 1
           reset_ball()

        
        if left_lives <= 0 or right_lives <=0:
            game_state = "WINNER"
            
        # Draw Graphics
        pygame.draw.aaline(screen, WHITE, (WIDTH//2, 0), (WIDTH//2, HEIGHT))
        pygame.draw.rect(screen, RED, l_rect)
        pygame.draw.rect(screen, BLUE, r_rect)
        pygame.draw.ellipse(screen, WHITE, b_rect)
        
        screen.blit(font.render(f"P1 Lives: {left_lives}", True, RED), (40, 20))
        label = "AI" if game_mode==1 else "P2"
        screen.blit(font.render(f"{label} Lives: {right_lives}", True, BLUE), (WIDTH-220, 20))
        
    elif game_state == "WINNER":
        # Winner is whoever still lives
        win_text = "P1 Wins!" if left_lives > 0 else ("AI WINS!" if game_mode==1 else "P2 WINS!")
        screen.blit(menu_font.render(win_text, True, YELLOW), (300, 200))
        screen.blit(font.render("Press SPACE for Menu", True, WHITE), (280, 300))
        
        
    # --- THESE MUST BE INDENTED TO STAY IN THE LOOP ---
    pygame.display.flip()
    clock.tick(60)
