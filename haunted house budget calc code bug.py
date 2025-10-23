#haunted house budget calculator
def spooky_bonus():
    return 50 

def haunted_budget(cost_per_ghost, number_of_ghosts):
    total_cost = cost_per_ghost * number_of_ghosts
    bonus = spooky_bonus()
    return total_cost + bonus

def spooky_bonus():
    return 50 

cost_per_ghost = 100
number_of_ghosts = 5

if number_of_ghosts > 0:
    total = haunted_budget(cost_per_ghost, number_of_ghosts)
else:
    total = 0

print("total haunting costs: $" + str(total))

if total > 500:
    print("Warning: Too many ghosts!")
