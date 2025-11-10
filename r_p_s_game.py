# -*- coding: utf-8 -*-
"""
Created on Fri Nov  7 14:52:04 2025

@author: domin
"""
from rich.console import Console

from rich.panel import Panel

from rich.columns import Columns

from rich.align import Align

from rich import box

import readchar

import random

console = Console()

options = ['r','p','s']

""" Dictionaries """

#r_p_s_dict = {'r': 'Rock', 'p': 'Paper', 's': 'Scissors'}

winner_dict = {}         
for index, letter in enumerate(options):
    winner_dict[(letter, options[index-1])] = 'Win'
    winner_dict[(options[index-1], letter)] = 'Lose'
    winner_dict[(letter, letter)] = 'Draw'
                 
message_dict = {'Win': 'Congratulations, you won!', 
                'Lose': 'Unlucky punk, you lose!', 
                'Draw': 'You both chose the same option, awkward!'}

emoji_dict = {'r': '🪨',
              'p': '📄',
              's': ':scissors:'}

" Returns colours of borders wanted dependant on player choice "
coloures_borders_dict = {'r': ['magenta','white','white'],
               'p': ['white','magenta','white'],
               's': ['white','white','magenta'],
               None: ['white','white','white']}
                 
""" Functions """

def ask_player_choice():
    """ Asks for player input repeatedly until input is r, p or s """
    correct_input = False
    while correct_input == False:        
        player_choice = readchar.readkey()
        correct_input = player_choice in {'r','p','s'}
        if correct_input == False:
            console.print('THIS WASN\'T ONE OF THE OPTIONS!!!', style = 'bold red on white')            
    return player_choice

def commence_battle():
    console.print(Align.center(Columns(['\n\nThe computer chose', 
                  show_color_option('\n  ' + emoji_dict[computer_choice] + '\n','red')])),
                  justify='center')
    win_lose_draw = winner_dict[(player_choice, computer_choice)]
    return message_dict[win_lose_draw]
    
def show_color_option(text_a_emoji, colour):
    """ Returns Panel of option with colour scheme """
    return Panel(text_a_emoji, border_style= colour, width = 9, box = box.HEAVY, padding = 0)
    
def refresh_page(player_choice = None):
    """ Print header, prompt and options """
    console.clear()
    console.rule('Rock, Paper, Scissors', align= 'center', characters = '#')
    console.print('\n\n')
    console.print('\n\nChoose your weapon! \n\
(Enter choice by inputing corresponding letter)\n\n',
                      style = 'purple on white', justify='center')
        
    buttons = create_buttons(player_choice)
    " Print 'buttons' "
    console.print(Align.center(Columns(buttons, align='center', equal=True )))
    
def create_buttons(player_choice: str):
    """ Creates visual buttons with coloured borders decided by 'colors' """
    output = []
    colors = coloures_borders_dict[player_choice]
    for index, (letter, emoji) in enumerate(emoji_dict.items()):
        output.extend(
            [ '[bold blue]\n\n' + letter + ':', show_color_option('\n  ' + emoji + '\n', colors[index]) ]
            )
    return output
    
""" MAIN GAME CODE """
    
with console.screen():
    continue_game = True
    
    while continue_game == True:
        refresh_page()
        " Ask player for their choice of rock, paper or scissors "
        player_choice = ask_player_choice()
        refresh_page(player_choice)
        " computer choice "
        computer_choice = random.choice(options)
    
        " Show player's and computer's choice and return who wins "
        result = commence_battle()
    
        " Print the game's result"
        print(result)
    
        console.print('\ng: Another Game?')
        console.print('\nAny Other Key: No thanks, I\'m bored!')
        continue_game = readchar.readkey() == 'g'
