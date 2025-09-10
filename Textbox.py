
#clip = VideoFileClip("C:\\Users\\sreej\\Downloads\\Gandhi Nagar 2nd Street Movie - Mohanlal Best Comedy Scene (1).mp4")
'''import pygame
from pygame import display,movie
pygame.init()
screen = pygame.display.set_mode((1024, 768))
background = pygame.Surface((1024, 768))

screen.blit(background, (0, 0))
pygame.display.update()

movie = pygame.movie.Movie('C:\Python27\1.mpg')
mrect = pygame.Rect(0,0,140,113)
movie.set_display(screen, mrect.move(65, 150))
movie.set_volume(0)
movie.play()'''
'''import pygame
from pygame import display,movie
pygame.init()
screen = pygame.display.set_mode((1024, 768))
background = pygame.Surface((1024, 768))

screen.blit(background, (0, 0))
pygame.display.update()

movie = pygame.movie.Movie("C:\\Users\\sreej\\Downloads\\Happy-Birthday.mpg")
mrect = pygame.Rect(0,0,140,113)
movie.set_display(screen, mrect.move(65, 150))
movie.set_volume(0)
movie.play()'''
import pygame
from moviepy.editor import *
pygame.init()
X = 1200
Y = 600
screen = pygame.display.set_mode((1200, 600))
def decider():
    width=400
    height=350
    radius=30
    img = pygame.image.load("Untitled design.png").convert()
    screen.blit(img, (0, 0))
    pygame.display.update()
    pygame.draw.circle(screen, (0, 255, 0),[width, height], radius, 3)
    pygame.display.update()
    import random
    V = random.randrange(1, 3)
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            if V==1:
                mouse = pygame.mouse.get_pos()
                if (width-mouse[0])**2+(height-mouse[1])**2<radius**2:
                    clip = VideoFileClip('untitled design (3).mp4')
                    clip.preview()
                    img = pygame.image.load("Untitled design (1).png").convert()
                    screen.blit(img, (0, 0))
                    pygame.display.update()


            if V==2:
                mouse = pygame.mouse.get_pos()
                if (width-mouse[0])**2+(height-mouse[1])**2<radius**2:
                    clip = VideoFileClip('untitled design (1).mp4')
                    clip.preview()
                    img = pygame.image.load("Untitled design (2).png").convert()
                    screen.blit(img, (0, 0))
                    pygame.display.update()
decider()