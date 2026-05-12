def eat_ghost(power_pellet_active, touching_ghost):
    can_eat = power_pellet_active and touching_ghost
    return can_eat

def score(touching_power_pellet, touching_dot):
    scored = touching_power_pellet or touching_dot
    return scored

def lose(power_pellet_active, touching_ghost):
    has_lost = touching_ghost and not power_pellet_active
    return has_lost

def win(has_eaten_all_dots, power_pellet_active, touching_ghost):
    has_won = has_eaten_all_dots and not lose(power_pellet_active, touching_ghost)
    return has_won 
