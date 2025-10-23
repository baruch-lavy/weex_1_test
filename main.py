from game_logic.game import init_game, play_round

# def draw():
#     count_p1_hearts = 0
#     count_p2_hearts = 0
#     for i in range(1,3):
#         for suit in game_dict[f'player_{i}']['suites']:
#             if suit == 'H':
#                 if i == 1:
#                     count_p1_hearts += 1
#                 else:
#                     count_p2_hearts += 1
#     if count_p1_hearts > count_p2_hearts:
#         return 'p1'
#     elif count_p2_hearts > count_p1_hearts:
#         return 'p2'   
                    

def main():
    game_dict = init_game()
    while len(game_dict['player_1']['hand']) > 0 and len(game_dict['player_2']['hand']) > 0:
        play_round(game_dict['player_1'],game_dict['player_2'])
    
    # for _ in range(26):
    #     play_round(game_dict['player_1'],game_dict['player_2'])
    
    if len(game_dict['player_1']['won_pile']) > len(game_dict['player_2']['won_pile']):
        print("AI player is won") 
    elif len(game_dict['player_2']['won_pile']) > len(game_dict['player_1']['won_pile']):
        print("humen player is won") 
    else:
        print('draw')
    

if __name__ == '__main__':
    main()