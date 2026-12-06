import pygame
from settings import *
from clickables import *
from button_effects import *



def tutorial_manager(screen):
    if game.tutorial_flag == 0 or game.tutorial_flag in game.tutorials_seen:
        return
    else:
        pygame.draw.rect(screen, "black", (pygame.Rect(75, 75, (game.SCREEN_WIDTH / 3.2), game.SCREEN_HEIGHT / 1.8)))
        pygame.draw.rect(screen, "white", (pygame.Rect(75, 75, (game.SCREEN_WIDTH / 3.2), game.SCREEN_HEIGHT / 1.8)), 5)

        match game.tutorial_flag:
            case 1:
                FONT = pygame.font.Font("assets/COPRGTB.TTF", (game.SCREEN_WIDTH // 128))
                title_surf = FONT.render(
                    """Welcome to Beytar Magic Academy! 
                 \nThese tutorials will pop up to explain specific mechanics\n whenever they become applicable. 
                 \n To start, you have a few things you need to know.
                 \n 1: You can pan the screen! Use WASD to do so now.
                 \n (try to make it so you can see light, fire, air, earth, water, dark,\n AND pure magic)
                 \n clear this, then click on pure magic to see the next tutorial""", 
                 True, "white")
                title_rect = title_surf.get_rect(center=((game.SCREEN_WIDTH / 3.2)/ 2 + 75 , (game.SCREEN_HEIGHT / 1.8)/2 +75))
                screen.blit(title_surf, title_rect)
                return
            case 2:
                FONT = pygame.font.Font("assets/COPRGTB.TTF", (game.SCREEN_WIDTH // 128))
                title_surf = FONT.render(
                    """Pure Magic and Tier 1 Nodes: 
                 \nAs you can see, Pure magic failed to do anything when clicked. 
                 \nIn order for pure magic to increase you need to first increase all \ncurrently unlocked nodes.
                 \n(This does mean that if you fully unlock a tier 2, you will need to \nincrease it as well.)
                 \nClicking on a node such as Fire or Water will increase it's value by \nthe value of Pure Magic.
                 \nOnce you have all unlcoked nodes at least 1 higher than the value \nof Pure, increasing pure becomes possible, though at the cost of \nall other nodes.
                 \nYou can now clear this and start playing, We'll let you know when \nthere's more to learn.""", 
                 True, "white")
                title_rect = title_surf.get_rect(center=((game.SCREEN_WIDTH / 3.2)/ 2 + 75 , (game.SCREEN_HEIGHT / 1.8)/2 +75))
                screen.blit(title_surf, title_rect)
                return
            case 3:
                FONT = pygame.font.Font("assets/COPRGTB.TTF", (game.SCREEN_WIDTH // 128))
                title_surf = FONT.render(
                    """Skip Tutorials?: 
                 \nIgnoring us hmm?.
                 \nPerhaps you've been here before, or have some other way to learn.
                 \nIf so, do you want to disable the tutorials?
                 \nClick the clear button if you want to keep tutorials, we then \nsuggest you click on Pure Magic.
                 \nOtherwise, if you want to disable tutorials, click the disable \nbutton""", 
                 True, "white")
                title_rect = title_surf.get_rect(center=((game.SCREEN_WIDTH / 3.2)/ 2 + 75 , (game.SCREEN_HEIGHT / 1.8)/2 +75))
                screen.blit(title_surf, title_rect)
                return 

