import pygame
pygame.init()
pygame.font.init()
WIDTH, HEIGHT = 800, 500
WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('PONG')
clock = pygame.time.Clock()
PADDLE_SPEED_INCREASE_EVENT = pygame.USEREVENT + 1
speed_increase_interval = 20_000
pygame.time.set_timer(PADDLE_SPEED_INCREASE_EVENT,speed_increase_interval)

# paddle
player_rect = pygame.Rect(100, HEIGHT//2, 10, 150) 
player_point = 0
opponent_rect = pygame.Rect(WIDTH-100, HEIGHT//2, 10, 150)
opponent_point = 0
paddle_speed = 10
# ball
ball_x_pos = WIDTH/2
ball_y_pos = HEIGHT//2
ball_radius = 5
ball_rect = pygame.Rect(ball_x_pos-ball_radius,
                        ball_y_pos-ball_radius, ball_radius*2, ball_radius*2)
BALL_SPEED_X = 3
BALL_SPEED_Y = 3
game_active  = False

FONT = pygame.font.SysFont('TimesNewroman', 15)
FONT2= pygame.font.SysFont('TImesnewroman',40)
FONT3 = pygame.font.SysFont('Timesnewroman',30)


def draw():
    WINDOW.fill('black')
    pygame.draw.rect(WINDOW, 'white', player_rect)
    pygame.draw.rect(WINDOW, 'white', opponent_rect)
    pygame.draw.circle(
        WINDOW, 'white', (ball_rect.center), ball_radius)
    player_text = FONT.render(f'PLAYER 1 : {player_point}', True, 'white')
    opponent_text = FONT.render(f'PLAYER 2 : {opponent_point}', True, 'white')
    player_text_rect = player_text.get_rect(topleft=(7, 10))
    opponent_text_rect = opponent_text.get_rect(topright=(WIDTH-7, 10))
    WINDOW.blit(player_text, player_text_rect)
    WINDOW.blit(opponent_text, opponent_text_rect)
    

    pygame.display.update()


def main():
    global BALL_SPEED_Y, BALL_SPEED_X, player_point, opponent_point,game_active,paddle_speed
    running = True
    while running:
        clock.tick(60)
        

        
    
        for events in pygame.event.get():
                if events.type == pygame.QUIT:
                    running = False

                    break
                if events.type == PADDLE_SPEED_INCREASE_EVENT:
                    paddle_speed*=2
        if game_active:        
            # paddle movement
            keys = pygame.key.get_pressed()
            if keys[pygame.K_UP] and opponent_rect.y > 0:
                opponent_rect.y -= paddle_speed
            if keys[pygame.K_DOWN] and opponent_rect.bottom < HEIGHT:
                opponent_rect.y += paddle_speed
            if keys[pygame.K_w] and player_rect.y > 0:
                player_rect.y -= paddle_speed
            if keys[pygame.K_s] and player_rect.bottom < HEIGHT:
                player_rect.y += paddle_speed
            # ball movement
            ball_rect.x += BALL_SPEED_X
            ball_rect.y += BALL_SPEED_Y
            if ball_rect.bottom >= HEIGHT:
                BALL_SPEED_Y *= -1
            if ball_rect.top <= 0:
                BALL_SPEED_Y *= -1
            # ball and paddle collison
            if ball_rect.colliderect(player_rect):
                ball_rect.left = player_rect.right
                BALL_SPEED_X *= -1.05
            if ball_rect.colliderect(opponent_rect):
                ball_rect.right = opponent_rect.left
                BALL_SPEED_X *= -1.05
            # score system
            if ball_rect.right >= WIDTH:
                player_point += 1
                ball_rect.center = (WIDTH//2, HEIGHT//2)
            if ball_rect.left <= 0:
                opponent_point += 1
                ball_rect.center = (WIDTH//2, HEIGHT//2)
        


            draw()
        else:
            WINDOW.fill('black')
            menu_text = FONT2.render('PONG GAME',False,'white')
            menu_text_rect = menu_text.get_rect(center=(WIDTH//2,100))
            WINDOW.blit(menu_text,menu_text_rect)
            start_button_rect = pygame.Rect(WIDTH//2-150,HEIGHT//2,menu_text_rect.width+100,50)
            pygame.draw.rect(WINDOW,(128,128,128),start_button_rect)
            start_button_text = FONT3.render('START',False,'black')
            start_button_text_rect = start_button_text.get_rect(center = start_button_rect.center)
            WINDOW.blit(start_button_text,start_button_text_rect)
            mouse_pos = pygame.mouse.get_pos()
            mouse_pressed= pygame.mouse.get_pressed()
            if start_button_rect.collidepoint(mouse_pos):
                if mouse_pressed[0]:
                    game_active = True

            pygame.display.update()


    pygame.quit()


if __name__ == '__main__':
    main()
