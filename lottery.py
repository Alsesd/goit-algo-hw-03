import random

min = 1
max = 1000
quantity = 5

def get_numbers_ticket(min, max, quantity):
    winnum = set()
    if quantity > (max - min + 1):
        return "Impossible"
    else:
        try:
            while len(winnum) < quantity:
                winnum.add(random.randrange(min, max))
            winner = list(winnum)
        except ValueError:
            return "Incorect argument`s values"
        except TypeError:
            return "Incorect argument`s type"
    return winner
        

print(get_numbers_ticket(min, max, quantity))