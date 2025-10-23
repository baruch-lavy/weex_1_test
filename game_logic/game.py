from utils.deck import create_deck, shuffle, compare_cards

def create_player(name:str) -> dict:
    player = {}
    
    player['hand'] = []
    player['won_pile'] = []
    if name is None:
        player['name'] = 'AI'
    else:
        player['name'] = name
        
    return player
        
def init_game() -> dict:
    game_dict = {}
    AI_player = create_player('AI')
    humen_player = create_player('Baruch')
    
    deck = create_deck()
    shuffeled_deck = shuffle(deck)
    
    AI_player['hand'] = shuffeled_deck[:26]
    humen_player['hand'] = shuffeled_deck[26:]
    
    game_dict['deck'] = shuffeled_deck
    game_dict['player_1'] = AI_player
    game_dict['player_2'] = humen_player
    
    return game_dict

def play_war(p1:dict,p2:dict):
    if len(p1['hand']) == 0 or len(p2['hand']) == 0:
        return 'there is no enough cards'
    # print('WAR')
    three_cards_from_each = []
    for i in range(2):
        for j in range(3):
            if len(p1['hand']) == 0 or len(p2['hand']) == 0:
                    return 'there is no enough cards'
            if i == 0:
                three_cards_from_each.append(p1['hand'].pop())
            else:
                three_cards_from_each.append(p2['hand'].pop())
                
    AI_card = p1['hand'].pop()
    humen_card = p2['hand'].pop()
    
    winner = winner = compare_cards(AI_card,humen_card)
    match winner:
        case 'p1':
            p1['won_pile'].append(three_cards_from_each)
        case 'p2':
            p2['won_pile'].append(three_cards_from_each)
        case 'WAR':
            play_war(p1,p2)   
            
def play_round(p1:dict,p2:dict):
    AI_card = p1['hand'].pop()
    humen_card = p2['hand'].pop()
    
    winner = compare_cards(AI_card,humen_card)
    
    match winner:
        case 'p1':
            p1['won_pile'].append(humen_card)
            p1['won_pile'].append(AI_card)
        case 'p2':
            p2['won_pile'].append(humen_card)
            p2['won_pile'].append(AI_card)
        case 'WAR':
            play_war(p1,p2)
            # res = play_war(p1,p2)
            # if res is not None:
            #     print(res)
            
    