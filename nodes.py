import pygame
from clickables import *
from settings import *

def create_nodes() -> list[Node]:
    #Tier 1
    fire = Node("Fire", 765, 860, "#ff9900", "#da9124")
    air = Node("Air", 895, 860, "#f3f3f3", "#cacaca")
    earth = Node("Earth", 1025, 860, "#7f6000", "#644e0b")
    water = Node("Water", 1155, 860, "#003cff", "#3030e4")
    light = Node("Light", 635, 850, "#faf4cf", "#e4dfc4")
    dark = Node("Dark", 1285, 850, "#434343", "#5F5F5F")
    #Pure
    pure = PureNode("Pure Magic", 960, 990, "#8a00f8", "#9d37f1")

    #Tier 2
    radiant = Node("Radiant", 120, 685, "#fcdf91", "#d3bc7e", tier = 2, parents = [light, fire]) #storm, life, prism, acid, aurora
    sound = Node("Sound", 240, 685, "#cebdb0", "#a89f98", tier = 2, parents = [light, air]) #whisper, resonance
    crystal = Node("Crystal", 360, 685, "#7f87f7", "#747ace", tier = 2, parents = [light, earth]) #glass, prism, resonance
    ice = Node("Ice", 480, 685, "#bddbfa", "#99bde0", tier = 2, parents = [light, water]) #storm, aurora
    smoke = Node("Smoke", 600, 685, "#b7b7b7", "#9c9c9c", tier = 2, parents = [fire, air]) #volcano, vapor
    magma = Node("Magma", 720, 685, "#ca7344", "#aa7153", tier = 2, parents = [fire, earth]) #glass, volcano, steampunk
    steam = Node("Steam", 840, 685, "#d6e1f2", "#abb4c2", tier = 2, parents = [fire, water]) #vapor, steampunk
    dust = Node("Dust", 1080, 685, "#e2c84b", "#b4a245", tier = 2, parents = [air, earth]) #glass, brick
    cloud = Node("Cloud", 1200, 685, "#efefef", "#bebebe", tier = 2, parents = [air, water]) #storm, cloud
    mud = Node("Mud", 1320, 685, "#6a4214", "#5e3e1a", tier = 2, parents = [earth, water]) #brick, life
    ash = Node("Ash", 1440, 685, "#413C3C", "#5F5555", tier = 2, parents = [dark, fire]) #volcano
    miasma = Node("Miasma", 1560, 685, "#3C4436", "#56634D", tier = 2, parents = [dark, air]) #death, miasma, acid
    metal = Node("Metal", 1680, 685, "#a5a5a5ff", "#83807dff", tier = 2, parents = [dark, earth]) #steampunk
    blood = Node("Blood", 1800, 685, "#a50909", "#b12121", tier = 2, parents = [dark, water]) #life, death
    shadow = Node("Shadow", 960, 685, "#2B2727FF", "#524C4CFF", tier = 2, parents = [dark, light]) #whisper, death

    #Tier 3
    whisper = Node("Whisper", 905, 510, "#999b96", "#757573", tier = 3, parents = [sound, shadow])
    storm = Node("Storm", 1015, 510, "#5964f9", "#626ad4", tier = 3, parents = [radiant, cloud, ice])
    life = Node("Life", 795, 510, "#8fff3d", "#76d333", tier = 3, parents = [radiant, blood, mud])
    death = Node("Death", 1125, 510, "#666666", "#868686", tier = 3, parents = [shadow, miasma, blood])
    glass = Node("Glass", 685, 510, "#DDDDDD00", "#C2C0C08A", tier = 3, parents = [crystal, magma, dust])
    volcano = Node("Volcano", 1235, 510, "#7A1204FF", "#94340EFF", tier = 3, parents = [smoke, magma, ash])
    vapor = Node("Vapor", 575, 510, "#D5ECECFF", "#AED3D3FF", tier = 3, parents = [smoke, steam, cloud, miasma])
    brick = Node("Brick", 1345, 510, "#945923FF", "#A8511EFF", tier = 3, parents = [dust, mud])
    steampunk = Node("Steampunk", 1455, 510, "#7e572bff", "#996d3aff", tier = 3, parents = [metal, steam, magma])
    prism = Node("Prism", 465, 510, "#f5e086ff", "#c5b46aff", tier = 3, parents = [radiant, crystal])
    acid = Node("Acid", 1565, 510, "#bbff00ff", "#9ec416ff", tier = 3, parents = [radiant, miasma])
    resonance = Node("Resonance", 355, 510, "#3a334eff", "#4d475cff", tier = 3, parents = [sound, crystal])
    aurora = Node("Aurora", 245, 510, "#2ae999ff", "#2dc284ff", tier = 3, parents = [ice, radiant])
    obsidian = Node("Obsidian", 1675, 510, "#210452ff", "#2c1457ff", tier = 3, parents = [ash, crystal, magma])
    

    #Make list to draw
    nodes = [pure, fire, air, earth, water, light, dark, 
             radiant, sound, crystal, ice, smoke, magma, steam, dust, cloud, mud, ash, miasma, metal, blood, shadow, 
             whisper, storm, life, death, glass, volcano, vapor, brick, steampunk, prism, acid, resonance, aurora, obsidian]
    return nodes


def draw_nodes(nodes:list[Node], screen: pygame.Surface):
    for node in nodes:
        node.draw_lines(screen)
    for node in nodes:
        node.draw(screen)


def pure_increment(pure: PureNode, active_nodes: list[Node]):
    targets = [n for n in active_nodes if n.type != ClickType.PURE]

    for node in targets:
        if node.value <= pure.value:
            return 1

    for node in targets:
        node.value -= pure.value

    pure.value += 1
    return 0


def reg_increment(node:Node, pure:PureNode):
    if node.is_unlocked == True:
        allowed = True
    else:
        allowed = False
    if len(node.parents) > 0:
        sufficient_ct = 0
        for parent in node.parents:
            if parent.value <= pure.value:
                return
            elif node.is_unlocked:
                sufficient_ct += 1
        if sufficient_ct == len(node.parents) and node.value < 100:
            for parent in node.parents:
                parent.value -= pure.value
    if allowed:
        if pure.value <= 1:
            node.value += 1
        elif node.tier >= (game.big_tier - 1):
            node.value += int((pure.value/node.tier))

