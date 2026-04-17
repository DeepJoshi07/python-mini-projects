import pygame
import time
from pygame.locals import *
import random

pygame.init()

red = (200,0,0) # sentences
blue = (51,153,255) #food
grey = (192,192,192) #background display
green = (51,102,0) #snake
yellow = (0,200,200) 

win_width = 600
win_height = 400

window = pygame.display.set_mode((win_width,win_height))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()
snake_block = 10
snake_speed = 15

font_style = pygame.font.SysFont("calibri",26)
score_font = pygame.font.SysFont("comicsansms",30)
# pygame.font.get_fonts()

def user_score(score):
    number = score_font.render("Score :"+str(score),True,red)
    window.blit(number,[0,0])

def game_snake(snake_block,snake_list):
    for x in snake_list:
        pygame.draw.rect(window,green,[x[0],x[1],snake_block,snake_block])

def message(msg):
    message_to_display = font_style.render(msg,True,red)
    window.blit(message_to_display,[win_width/6, win_height/3])

def game_loop():
    game_over = False
    game_close = False

    x1 = win_width/2
    y1 = win_height/2

    x1_change = 0
    y1_change = 0

    snake_list = []
    snake_length = 1

    foodx = round(random.randrange(0,win_width - snake_block)/10.0)*10.0
    foody = round(random.randrange(0,win_height - snake_block)/10.0)*10.0

    while not game_over:

        while game_close == True:
            window.fill(grey)
            message("Press P to play Q to quit!")
            user_score(snake_length-1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                       return False
                    if event.key == pygame.K_p:
                        return True
        
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == K_LEFT:
                    x1_change = -snake_block
                    y1_change = 0
                if event.key == K_RIGHT:
                    x1_change = snake_block
                    y1_change = 0
                if event.key == K_UP:
                    x1_change = 0
                    y1_change = -snake_block
                if event.key == K_DOWN:
                    x1_change = 0
                    y1_change = snake_block

        x1 += x1_change
        y1 += y1_change

        if x1 >= win_width or x1 < 0 or y1 >= win_height or y1 < 0:
            game_close = True

        window.fill(grey)
        pygame.draw.rect(window,yellow,[foodx,foody,snake_block,snake_block])

        snake_head = [x1,y1]
        snake_list.append(snake_head)

        if len(snake_list) > snake_length:
            del snake_list[0]
        
        for block in snake_list[:-1]:
            if block == snake_head:
                game_close = True
        
        game_snake(snake_block,snake_list)
        user_score(snake_length - 1)

        pygame.display.update()

        if x1 == foodx and y1 == foody:
            foodx = round(random.randrange(0,win_width - snake_block)/10.0)*10.0
            foody = round(random.randrange(0,win_height - snake_block)/10.0)*10.0
            snake_length += 1
        
        clock.tick(snake_speed)


def main():
    running = True
    while running:
        restart = game_loop()
        if not restart:
            running = False
    pygame.quit()
    quit()

main()