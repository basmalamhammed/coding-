def eat_ghost (power , ghost_touching):
    if power and ghost_touching:
        return True 
    else:
        return False
def score(power,dot_touching):
    if power or dot_touching:
        return True
    else :
        return False
def lose (power , ghost_touching):
    if ghost_touching and not power:
        return True 
    else : 
        return False 
def win (eaten_all_dots , power , ghost_touching):
    if eaten_all_dots and not lose (power , ghost_touching):
        return True 
    else : 
        return False 
