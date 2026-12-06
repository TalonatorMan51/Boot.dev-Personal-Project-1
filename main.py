import pygame, sys
from settings import *
from clickables import *
from nodes import *
from title_functions import *
from button_effects import *
from initialize import *
from options_menu import *
from tutorials import *

def main():
    initialize()
    clock = pygame.time.Clock()
    dt = 0.0
    screen = game.screen
    pygame.display.set_caption(f"{TITLE}")
    game.running = True

    title_menu = create_title_buttons()
    options_menu = create_options()
    resolution_select = create_res()
    nodes = create_nodes()
    #Button creation for special buttons
    settings = Button("@", 50, 50, "#8a00f8", "#9d37f1", effect = options_button, 
                     height = 30, width = 30, font_size = 25, font_file = "assets/webdings.ttf")
    clear_button = Button("clear", (game.SCREEN_WIDTH / 3.2)/ 2 + 75 , (game.SCREEN_HEIGHT / 1.8) + 35, "#8a00f8", "#9d37f1", effect = clear_tutorial,
                           height = 50, width = 100, font_size = (game.SCREEN_WIDTH // 120))
    disable_button = Button("disable", (game.SCREEN_WIDTH / 3.2)/ 2 + 200 , (game.SCREEN_HEIGHT / 1.8) + 35, "#8a00f8", "#9d37f1", effect = disable_tutorial,
                           height = 50, width = 100, font_size = (game.SCREEN_WIDTH // 120))




    while game.running:
        #Resolution change
        if game.pending_resolution:
            w, h = game.pending_resolution
            game.set_resolution(w, h)
            game.pending_resolution = None

            title_menu = create_title_buttons()
            options_menu = create_options()
            resolution_select = create_res()

        events = pygame.event.get()
        mouse_pos = pygame.mouse.get_pos()
        screen = pygame.display.get_surface()

        #Global events like Quit
        for event in events:
            if event.type == pygame.QUIT:
                game.running = False

        #Background color
        screen.fill("#22211F")

        #State Handling
        if game.state == GameState.TITLE:
            handle_title(screen, events, mouse_pos, title_menu)
        elif game.state == GameState.OPTIONS:
            handle_options(screen, events, mouse_pos, options_menu, resolution_select)
        elif game.state == GameState.GAME:
            handle_game(screen, events, mouse_pos, nodes, settings, clear_button, disable_button)

        #Display and dt (which is unused right now)
        dt = clock.tick(60) / 1000
        pygame.display.flip()

pygame.quit()



def handle_title(screen, events, mouse_pos, title_menu):
    for button in title_menu:
        button.check_hover(mouse_pos)

    for event in events:
        for button in title_menu:
            if button.is_clicked(event):
                button.click()

    draw_title(screen, title_menu)


def handle_options(screen, events, mouse_pos, options_menu, resolution_select):
    for button in options_menu:
        button.check_hover(mouse_pos)

    if game.opt_res:
        for button in resolution_select:
            button.check_hover(mouse_pos)


    for event in events:
        for button in options_menu:
            if button.is_clicked(event):
                button.click()
        if game.opt_res:
            for button in resolution_select:
                if button.is_clicked(event):
                    button.click()

    draw_options(screen, options_menu)
    if game.opt_res == True:
        draw_options(screen, resolution_select)


def handle_game(screen, events, mouse_pos, nodes, settings, clear_button, disable_button):    
    pure_node = nodes[0]


    for node in nodes:
        node.check_hover(mouse_pos)
    settings.check_hover(mouse_pos)
    if game.tutorial_flag != 0:
        clear_button.check_hover(mouse_pos)
        if game.tutorial_flag == 3:
            disable_button.check_hover(mouse_pos)

    active_nodes: list[Node] = []
    pure_nodes: list[Node] = []
    for node in nodes:

        #check if unlocked
        if node.is_unlocked == True:
            
            #skip higher tiers that are unlocked but have not been used
            if node.tier > 1:
                if node.value <= 1:
                    continue

            #check highest tier
            if node.tier > game.big_tier:
                game.big_tier = node.tier

            #add to active list
            active_nodes.append(node)

    #if node tier is at least lower 2 than highest active tier, do not include for pure to pull from.
    for active in active_nodes:
        if active.tier >= (game.big_tier - 1):
            pure_nodes.append(active)

    #Pure node flashes red if insufficient mana of all needed types
    if game.PURE_FLASH:
        current_time = pygame.time.get_ticks()
        if current_time - game.flash_start >= game.flash_dur:
            pure_node.hover_color = "#9d37f1"
            pure_node.color = "#8a00f8"
            game.PURE_FLASH = False

    #The actual actions players can take.
    for event in events:
        for node in nodes:
            if node.is_clicked(event):
                if node.type == ClickType.NODE:
                    if 2 not in game.tutorials_seen and 3 not in game.tutorials_seen:
                        game.tutorial_flag = 3
                    reg_increment(node, pure_node)
                if node.type == ClickType.PURE:
                    if 2 not in game.tutorials_seen:
                        game.tutorial_flag = 2
                    flash = pure_increment(node, pure_nodes)
                    if flash == 1:
                        pure_node.hover_color = "#bb293f"
                        pure_node.color = "#df0829"
                        game.PURE_FLASH = True
                        game.flash_start = pygame.time.get_ticks()
        if settings.is_clicked(event):
            settings.click()
        if clear_button.is_clicked(event):
            clear_button.click()
        if disable_button.is_clicked(event):
            disable_button.click()

    for node in nodes:
        node.update()

    if 1 not in game.tutorials_seen:
        game.tutorial_flag = 1

    draw_nodes(nodes, screen)
    settings.draw(screen)
    tutorial_manager(screen)
    if game.tutorial_flag != 0:
        clear_button.draw(screen)
        if game.tutorial_flag == 3:
            disable_button.draw(screen)
    else:
        clear_button.is_hovered = False
        disable_button.is_hovered = False

if __name__ == "__main__":
    main()
