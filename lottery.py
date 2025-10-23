import random

min = 1
max = 1000
quantity = 5

def get_numbers_ticket(min, max, quantity):
    winnum = set()
    if min >= 0 and min < 1000:
        if max > 0 and max <= 1000:
            if quantity > (max - min + 1):
                return "Impossible"
            else:
                try:
                    while len(winnum) < quantity:
                        winnum.add(random.randrange(min, max))
                    winner = list(winnum)
                except ValueError:
                    winner = []
                    return winner
                except TypeError:
                    winner = []
                    return winner
            list.sort(winner)
            return winner
        else:
            winner = []
            return winner
    else:
        winner = []
        return winner
        

print(get_numbers_ticket(min, max, quantity))