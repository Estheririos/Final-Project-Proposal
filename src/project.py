import pygame
import sys
import random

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
BLACK, DARK_RED = (20, 20, 20), (150, 0, 0)

#bg
Goodside = pygame.image.load("Goodside.PNG").convert()
Goodside = pygame.transform.scale(Goodside, (WIDTH, HEIGHT))
Evilside = pygame.image.load("Evilside.PNG"). convert()
Evilside = pygame.transform.scale(Evilside, (WIDTH, HEIGHT))

backgrounds = [Goodside, Evilside]
SWITCH_INTERVALS = [7000, 2000] 


#Buttons size and shape
start_btn = pygame.Rect(WIDTH // 2 - 80, 350, 200, 50)
quit_btn = pygame.Rect(WIDTH // 2 - 80, 430, 200, 50)

def draw_button(rect, text, mouse_pos, current_bg):
    if current_bg == 0:
        base_color = PINK
        hover_color = WHITE
        text_color = RED
    else:
        base_color = DARK_RED
        hover_color = WHITE
    
    color = hover_color if rect.collidepoint(mouse_pos) else base_color
    pygame.draw.rect(screen, color, rect, border_radius=8)

    text_surf = btn_font.render(text, True, PINK if color == RED else RED)
    text_rect = text_surf.get_rect(center = rect.center)
    screen.blit(text_surf, text_rect)

def draw_title(current_bg):
        title_text = "Loving You"
        title_color = PINK if current_bg == 0 else DARK_RED
        outline_color = BLACK if current_bg == 0 else (45, 45, 45)
        outline_thickness = 3

        #title glitch 
        if current_bg:
            center_pos = (
                WIDTH // 2 + random.randint(-15, 15),
                130 + random.randint(-6, 6),
            )
        else:
            center_pos = (WIDTH // 2, 130)
        
        outline_surf = title_font.render(title_text, True, outline_color)
        title_surf = title_font.render(title_text, True, title_color)

        for dx in range(-outline_thickness, outline_thickness + 1):
            for dy in range(-outline_thickness, outline_thickness + 1):
                if dx != 0 or dy != 0:
                    outline_rect = outline_surf.get_rect(center=(center_pos[0] + dx, center_pos[1] + dy))
                    screen.blit(outline_surf, outline_rect)

        title_rect = title_surf.get_rect(center=center_pos)
        screen.blit(title_surf, title_rect)


def main():

    current_bg = 0 
    last_switch = pygame.time.get_ticks()
    glitch_end_time = 0
    GLITCH_DURATION = 250
    
    while True:
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if start_btn.collidepoint(event.pos):
                        print("Starting!")
                    elif quit_btn.collidepoint(event.pos):
                        pygame.quit()
                        sys.exit()

        now = pygame.time.get_ticks()
        if now - last_switch >= SWITCH_INTERVALS[current_bg]:
            current_bg = (current_bg + 1) % len(backgrounds)
            last_switch = now
            glitch_end_time = now + GLITCH_DURATION

        bg = backgrounds[current_bg]
        screen.blit(backgrounds[current_bg], (0, 0))

        if now < glitch_end_time:
            bg_w, bg_h = bg.get_size()
            for _ in range(12):
                slice_y = random.randint(0, bg_h - 30)
                slice_h = random.randint(5, 30)
                offset_x = random.randint(-35, 35)
                slice_rect = pygame.Rect(0, slice_y, bg_w, slice_h)
                screen.blit(bg, (offset_x, slice_y), area=slice_rect)


        draw_title(current_bg)
        draw_button(start_btn, "Start", mouse_pos, current_bg)
        draw_button(quit_btn, "Quit", mouse_pos, current_bg)
        
        pygame.display.flip()
        clock.tick(60)
        



if __name__ == "__main__":
    main()