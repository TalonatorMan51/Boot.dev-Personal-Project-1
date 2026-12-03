import pygame
from settings import *
from clickables import *
from button_effects import *



def tutorial_manager(screen):
    if game.tutorial_flag == 0 or game.tutorial_flag in game.tutorials_seen:
        return
    elif game.tutorial_flag == 1:
        pygame.draw.rect(screen, "black", (pygame.Rect(75, 75, (game.SCREEN_WIDTH / 3.2), game.SCREEN_HEIGHT / 1.8)))
        pygame.draw.rect(screen, "white", (pygame.Rect(75, 75, (game.SCREEN_WIDTH / 3.2), game.SCREEN_HEIGHT / 1.8)), 5)

        FONT = pygame.font.Font("assets/COPRGTB.TTF", (game.SCREEN_WIDTH // 128))
        title_surf = FONT.render(f"Hello! \nThis is a tutorial that does not work yet.", True, "white")
        title_rect = title_surf.get_rect(center=((game.SCREEN_WIDTH / 3.2)/ 2 + 75 , (game.SCREEN_HEIGHT / 1.8)/2 +75))
        screen.blit(title_surf, title_rect)
 

