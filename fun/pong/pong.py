import pygame
import random

# constants for the windows width and height values
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720

# the RGB values for the colors used in the game
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)
 

def main():
    # initialize pygame library... absolutely necessary stuff
    pygame.init()

    # create a screen or window
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("PingPong")

    # Game Setup
    '''
    these are player paddles 
    '''
    paddle1 = pygame.Rect(30, SCREEN_HEIGHT // 2 - 50, 7, 100)
    paddle2 = pygame.Rect(SCREEN_WIDTH - 50, SCREEN_HEIGHT // 2 - 50, 7, 100)

    # track by how much the players' paddles move per frame
    paddle1_move = 0
    paddle2_move = 0

    # ball setup
    ball_rect = pygame.Rect(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, 25, 25)
    ball_accel_x = random.randint(2, 4) * 0.1
    ball_accel_y = random.randint(2, 4) * 0.1

    # randomize ball direction
    if random.randint(1, 2) == 1:
        ball_accel_x *= -1
    if random.randint(1, 2) == 1:
        ball_accel_y *= -1

    # draw initial screen
    pygame.draw.rect(screen, COLOR_WHITE, paddle1)
    pygame.draw.rect(screen, COLOR_WHITE, paddle2)
    pygame.draw.rect(screen, COLOR_WHITE, ball_rect)
    pygame.display.update()

    # create clock
    clock = pygame.time.Clock()
    started = False

    x=0.0000
    # game loop
    while True:
        deltaTime = clock.tick(60)

        screen.fill(COLOR_BLACK)

        # start screen before gameplay
        if not started:
            font = pygame.font.SysFont('freesansbold', 30)
            text = font.render("Press Space to Start", True, COLOR_WHITE)
            textRect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(text, textRect)
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    started = True
            continue

        # --- Event Handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.KEYDOWN:
                # PLAYER 1
                if event.key == pygame.K_w:
                    paddle1_move = -0.5
                if event.key == pygame.K_s:
                    paddle1_move = 0.5
                # PLAYER 2
                if event.key == pygame.K_UP:
                    paddle2_move = -0.5
                if event.key == pygame.K_DOWN:
                    paddle2_move = 0.5

            elif event.type == pygame.KEYUP:
                if event.key in [pygame.K_w, pygame.K_s]:
                    paddle1_move = 0
                if event.key in [pygame.K_UP, pygame.K_DOWN]:
                    paddle2_move = 0

        # move paddles
        paddle1.top += paddle1_move * deltaTime
        paddle2.top += paddle2_move * deltaTime

        # keep paddles in bounds
        if paddle1.top < 0: paddle1.top = 0
        if paddle1.bottom > SCREEN_HEIGHT: paddle1.bottom = SCREEN_HEIGHT
        if paddle2.top < 0: paddle2.top = 0
        if paddle2.bottom > SCREEN_HEIGHT: paddle2.bottom = SCREEN_HEIGHT

        # move the ball if started
        if started:
            ball_rect.left += ball_accel_x * deltaTime
            ball_rect.top += ball_accel_y * deltaTime

        # bounce off top/bottom
        if ball_rect.top <= 0 or ball_rect.bottom >= SCREEN_HEIGHT:
            ball_accel_y *= -1

        # if ball goes off left/right, reset game
        if ball_rect.left <= 0 or ball_rect.right >= SCREEN_WIDTH:
            started = False
            ball_rect.center = (SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
            ball_accel_x = random.randint(2, 4) * 0.1 * random.choice([-1, 1])+x
            ball_accel_y = random.randint(2, 4) * 0.1 * random.choice([-1, 1])+x

        x+=0.0001 
        # paddle collisions
        if paddle1.colliderect(ball_rect) and ball_accel_x < 0:
            ball_accel_x *= -1
        if paddle2.colliderect(ball_rect) and ball_accel_x > 0:
            ball_accel_x *= -1

        # draw paddles and ball
        pygame.draw.rect(screen, COLOR_WHITE, paddle1)
        pygame.draw.rect(screen, COLOR_WHITE, paddle2)
        pygame.draw.rect(screen, COLOR_WHITE, ball_rect)

        # update display
        pygame.display.update()


if __name__ == '__main__':
    main()
