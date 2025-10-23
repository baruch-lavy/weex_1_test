import random

def creat_card(rank:str,suite:str) -> dict:
    card = {} 
    match rank:
        case '2':
            card['rank'] = rank
            card['value'] = 2
            card['suite'] = suite
        case '3':
            card['rank'] = rank
            card['value'] = 3
            card['suite'] = suite
        case '4':
            card['rank'] = rank
            card['value'] = 4
            card['suite'] = suite
        case '5':
            card['rank'] = rank
            card['value'] = 5
            card['suite'] = suite
        case '6':
            card['rank'] = rank
            card['value'] = 6
            card['suite'] = suite
        case '7':
            card['rank'] = rank
            card['value'] = 7
            card['suite'] = suite
        case '8':
            card['rank'] = rank
            card['value'] = 8
            card['suite'] = suite
        case '9':
            card['rank'] = rank
            card['value'] = 9
            card['suite'] = suite
        case '10':
            card['rank'] = rank
            card['value'] = 10
            card['suite'] = suite
        case 'J':
            card['rank'] = rank
            card['value'] = 11
            card['suite'] = suite
        case 'Q':
            card['rank'] = rank
            card['value'] = 12
            card['suite'] = suite
        case 'K':
            card['rank'] = rank
            card['value'] = 13
            card['suite'] = suite
        case 'A':
            card['rank'] = rank
            card['value'] = 14
            card['suite'] = suite
    return card        

def compare_cards(p1_card:dict,p2_card:dict) -> str:
    if p1_card['value'] > p2_card['value']:
        return 'p1'
    elif p2_card['value'] > p1_card['value']:
        return 'p2'
    else:
        return 'WAR'

def create_deck() -> list[dict]:
    ranks = [str(i) for i in range(2,11)] + [ 'J','Q','K','A'] 
    suits = ['H','C','D','S']
    cards = [] 
    for i in range(4):
        for j in range(13):
            cards.append(creat_card(ranks[j],suits[i]))
    return cards

def shuffle(deck:list[dict]) -> list[dict]:
    for _ in range(1000):
        num_1 = random.randint(0,51)
        num_2 = random.randint(0,51)
        
        temp = deck[num_1]
        deck[num_1] = deck[num_2]
        deck[num_2] = temp
    return deck



