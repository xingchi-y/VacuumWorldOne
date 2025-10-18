import random

def execute_action(env, action, score, murphy=False):
    """Execute agent's action, update environment and score.
    Performance measure:
        - Move cost:  -1 per step
        - SUCK cost:  -5 only if action was unnecessary
        - Final clean reward: +100
    """
    x, y = env.agent_pos
    size = env.size

    if action == "SUCK":
        if env.grid[x][y] == 0:  # means it was clean before sucking
            score -= 5

        # Murphy’s law: 25% chance the suck fails or toggles
        if murphy and random.random() < 0.25:
            env.grid[x][y] = 1 - env.grid[x][y]
        else:
            env.grid[x][y] = 0

    elif action == "NOP":
        pass

    else:
        # Movement logic
        if action == "UP" and x > 0:
            x -= 1
        elif action == "DOWN" and x < size - 1:
            x += 1
        elif action == "LEFT" and y > 0:
            y -= 1
        elif action == "RIGHT" and y < size - 1:
            y += 1
        env.agent_pos = (x, y)
        score -= 1

    return score
