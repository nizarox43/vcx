import pygame , sys
import random
pygame.init()
def ball_animation():
    global ball_speed_x , ball_speed_y
    ball.x += ball_speed_x
    ball.y += ball_speed_y
    if ball.top <=0 or ball.bottom>= H:
        ball_speed_y*= -1
    if ball.left <= 0 or ball.right >= W:
      ball_restar()
        
    if ball.colliderect(player) or ball.colliderect(opponent):
          ball_speed_x *= -1
def player_animation():
    player.y += player_speed
    if player.top <=0:
        player.top = 0
    if player.bottom >= H:
        player.bottom = H
def opponent_animation():
    if opponent.top < ball.y:
        opponent.top += opponent_speed
    if opponent.bottom > ball.y:
        opponent.bottom -= opponent_speed
def ball_restar():
    global ball_speed_x , ball_speed_y
    ball.center = (W/2 , H/2)
    ball_speed_y *= random.choice((1 , -1))
    ball_speed_x *= random.choice((-1 , 1))
W , H = 1200 , 800
clock = pygame.time.Clock()
window = pygame.display.set_mode((W , H))
pygame.display.set_caption("ping pong")

ball = pygame.Rect(W/2 - 15 , H/2 - 15, 30 , 30)
player = pygame.Rect(W -20 , H/2 -70 , 10 , 140)
opponent = pygame.Rect(10 , H/2 -70  , 10 , 140 )
run = True


bg_color = pygame.Color('grey12')
light_grey = (20 , 200 , 200)
ball_speed_x = 7  * random.choice((1 , -1))
ball_speed_y = 7  * random.choice((1 , -1))
player_speed = 0
opponent_speed = 7
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key ==pygame.K_DOWN:
                player_speed += 7
            if event.key ==pygame.K_UP:
                player_speed -= 7
        if event.type == pygame.KEYUP:
            if event.key ==pygame.K_DOWN:
                player_speed -= 7
            if event.key ==pygame.K_UP:
                player_speed += 7

           
    ball_animation()
    player_animation()
    opponent_animation()
    window.fill(bg_color)
    pygame.draw.rect(window , light_grey , player)
    pygame.draw.rect(window , light_grey , opponent)
    pygame.draw.ellipse(window , light_grey , ball)
    pygame.draw.aaline(window , light_grey , (W/2  ,0), (W/2 , H))
    pygame.display.flip()
    clock.tick(60)  