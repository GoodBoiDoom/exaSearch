import pygame
import random
# constants for the windows width and height values
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720

# the RGB values for the colors used in the game
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)

def main():
    #initialize pygame library...absolutely neccessary stuff
    pygame.init()

    #this creates a screen or window
    screen=pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))

    #this sets the window title 
    pygame.display.set_caption("PingPong")

    #GameSetup
    '''
    these are player paddles 
    '''

    #creating a clock to keep track of time ,helps to determine when to start and end 
    clock=pygame.time.Clock() 
    started=False


    paddle1=pygame.Rect(30,0,7,100)
    paddle2= pygame.Rect(SCREEN_WIDTH - 50, 0, 7, 100)

    # this is to track by how much the players' paddles will move per frame
    paddle1_move = 0
    paddle2_move = 0

    # this is the rectangle that represents the ball
    ball_rect = pygame.Rect(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, 25, 25)

    # determine the x and y speed of the ball 
    ball_accel_x = random.randint(2, 4) * 0.1
    ball_accel_y = random.randint(2, 4) * 0.1
    # randomize the direction of the ball 
    if random.randint(1, 2) == 1:
        ball_accel_x *= -1
    if random.randint(1, 2) == 1:
        ball_accel_y *= -1
    # draw player 1 and player 2's paddle rects with the white color
    pygame.draw.rect(screen, COLOR_WHITE, paddle1)
    pygame.draw.rect(screen, COLOR_WHITE, paddle2)

    # draw the ball with the white color
    pygame.draw.rect(screen, COLOR_WHITE, ball_rect)

    # update the display (this is necessary for Pygame)
    pygame.display.update()

    # determine the x and y speed of the ball (0.1 is just to scale the speed down)
    ball_accel_x = random.randint(2, 4) * 0.1
    ball_accel_y = random.randint(2, 4) * 0.1

    

    #fps
    deltaTime=clock.tick(60)

    
        

    #gameLoop
    while 1:
        """
        setting the background colour to black 
        needs to be called multiple times 
        """
        screen.fill(COLOR_BLACK)

        #making the ball move after 3 seconds
        if not started:
            #load a font
            font = pygame.font.SysFont('freesansbold',30)
        
            #draw some text to the center of the screen 
            text = font.render("Press Space to Start",True,COLOR_WHITE)
            textRect=text.get_rect()
            textRect.center=(SCREEN_WIDTH//2,SCREEN_HEIGHT//2)
            screen.blit(text,textRect)

            #update display
            pygame.display.flip()

            clock.tick(60)

            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    pygame.quit()
                    return
                if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_SPACE:
                        started=True
            continue 
        #checking for events 
        for event in pygame.event.get():

           #if user exits the window 
            if(event.type==pygame.QUIT):
                 return #exits the function
            # if the ball goes out of bounds, end the game
            if ball_rect.left <= 0 or ball_rect.left >= SCREEN_WIDTH:
                return

            # if the ball is getting close to the top (15 is an arbitrary number, but I found that it worked great)
            if ball_rect.top < 0:
                # invert its vertical velocity
                ball_accel_y *= -1
                # add a bit of y to it to not trigger the above code again
                ball_rect.top = 0
            # do the same thing with the bottom
            if ball_rect.bottom >=SCREEN_HEIGHT - ball_rect.height:
                ball_accel_y *= -1
                ball_rect.top = SCREEN_HEIGHT - ball_rect.height

            """
            if paddle_1_rect collides with the ball and the ball is in front of it,
            change the speed of the ball and make it move a little in the other way
            """
            if paddle1.colliderect(ball_rect) and paddle1.left < ball_rect.left:
                ball_accel_x *= -1
                ball_rect.left += 5
            # do the same with paddle_2_rect
            if paddle2.colliderect(ball_rect) and paddle2.left > ball_rect.left:
                ball_accel_x *= -1
                ball_rect.left -= 5

            # if the game is started (after 3 seconds this is true)
            if started:
            # move the ball
                ball_rect.left += ball_accel_x * deltaTime
                ball_rect.top += ball_accel_y * deltaTime

            #if the user is pressing a key
            if event.type==pygame.KEYDOWN:

            #PLAYER 1
                #if key is W or arrow up set the movement of paddle1 to go up
                if(event.key==pygame.K_w):
                    paddle1_move=-0.5
                # if S
                if(event.key==pygame.K_s):
                    paddle1_move=0.5
                #PLAYER 2
                #if arrow up is set for up
                if(event.key==pygame.K_UP):
                    paddle2_move=-0.5
                #if arrow down for down
                if(event.key==pygame.K_DOWN):
                    paddle2_move=0.5

                #if key is released 
                if event.type==pygame.KEYUP:
                    if event.key == pygame.K_w or event.key == pygame.K_s:
                        paddle1_move = 0.0
                    if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                        paddle2_move = 0.0
                
                '''"""
                move paddle_1 and paddle_2 according to their `move` variables
                we also multiply the `move` variable by the delta time to keep movement consistent through frames
                """'''
                paddle1.top += paddle1_move * deltaTime
                paddle2.top += paddle2_move * deltaTime
 

if __name__ == '__main__' :
    main()