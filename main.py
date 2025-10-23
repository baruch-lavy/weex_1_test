from game_logic.game import init_game, play_round

def main():
    game_dict = init_game()
    for _ in range(26):
        play_round(game_dict['player_1'],game_dict['player_2'])
        # print(f'ROUND {_}')
        # print(len(game_dict['player_1']['won_pile']))
        # print(len(game_dict['player_2']['won_pile']))
    
    if len(game_dict['player_1']['won_pile']) > len(game_dict['player_2']['won_pile']):
        print("AI player is won") 
    elif len(game_dict['player_2']['won_pile']) > len(game_dict['player_1']['won_pile']):
        print("humen player is won") 
    else:
        print('draw')
    

if __name__ == '__main__':
    main()