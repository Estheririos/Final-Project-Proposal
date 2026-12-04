import pygame
import sys

pygame.init()

#main menu window

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Visual Novel")
clock = pygame.time.Clock()

#Font features and colors
title_font = pygame.font.SysFont("arial", 54, bold=True)
btn_font = pygame.font.SysFont("arial", 32)
WHITE, RED, PINK = (255, 255, 255), (255, 0, 0), (255, 182, 193)

#bg
Goodside = pygame.image.load("Goodside.PNG").convert()
Goodside = pygame.transform.scale(Goodside, (WIDTH, HEIGHT))

Evilside = pygame.image.load("Evilside.PNG"). convert()
Evilside = pygame.transform.scale(Evilside, (WIDTH, HEIGHT))

backgrounds = [Goodside, Evilside]
SWITCH_INTERVALS = 9000 


#Buttons size and shape
start_btn = pygame.Rect(WIDTH // 2 - 100, 280, 200, 50)
quit_btn = pygame.Rect(WIDTH // 2 - 100, 360, 200, 50)

def draw_button(rect, text, mouse_pos):
    #color change when hover
    color = WHITE if rect.collidepoint(mouse_pos) else PINK
    pygame.draw.rect(screen, color, rect, border_radius=8)

    text_surf = btn_font.render(text, True, PINK if color == RED else RED)
    
    text_rect = text_surf.get_rect(center = rect.center)
    screen.blit(text_surf, text_rect)

def main():

    current_bg = 0 
    last_switch = pygame.time.get_ticks()
    
    while True:
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        now = pygame.time.get_ticks()
        if now - last_switch >= SWITCH_INTERVALS:
            current_bg = (current_bg + 1) % len(backgrounds)
            last_swicth = now

        screen.blit(backgrounds[current_bg], (0, 0))

        draw_button(start_btn, "Start", mouse_pos)
        draw_button(quit_btn, "Quit", mouse_pos)
        
        pygame.display.flip()
        clock.tick(60)
        



if __name__ == "__main__":
    main()