import random

# ---------- Base Agents ----------

class ReflexAgent:
    # (i) Simple Reflex Agent
    def __init__(self):
        # 3x3 position (row, col)
        self.path = [(0, 0), (0, 1), (0, 2), (1, 2), (1, 1), (1, 0), (2, 0), (2, 1), (2, 2)]
        self.target_idx = 0
        self.initialized = False

    def act(self, env):
        x, y = env.agent_pos
        if env.grid[x][y] == 1:
            return "SUCK"

        return self.get_next_move(env)

    def get_next_move(self, env):
        x, y = env.agent_pos

        # initial: find the nearest target_idx
        if not self.initialized:
            distances = [abs(px - x) + abs(py - y) for px, py in self.path]
            self.target_idx = distances.index(min(distances))
            self.initialized = True

        tx, ty = self.path[self.target_idx]
        if (x, y) == (tx, ty):
            self.target_idx = (self.target_idx + 1) % len(self.path)
            tx, ty = self.path[self.target_idx]

        # get the action
        if tx < x:
            return "UP"
        elif tx > x:
            return "DOWN"
        elif ty < y:
            return "LEFT"
        elif ty > y:
            return "RIGHT"
        else:
            return "NOP"


class RandomAgent:
    # (ii) Randomized Agent
    def act(self, env):
        return random.choice(["UP", "DOWN", "LEFT", "RIGHT", "SUCK", "NOP"])


class MurphyReflexAgent():
    # (iii) Reflex Agent under Murphy’s Law

    def __init__(self):
        self.inner_agent = ReflexAgent()

    def act(self, env):
        x, y = env.agent_pos

        # real status
        actual_dirty = (env.grid[x][y] == 1)

        # 10% wrong answer
        if random.random() < 0.1:
            sensed_dirty = not actual_dirty
        else:
            sensed_dirty = actual_dirty

        # use wrong decision
        if sensed_dirty:
            return "SUCK"
        else:
            return self.inner_agent.get_next_move(env)


class MurphyRandomAgent(RandomAgent):
    # (iv) Randomized Agent under Murphy’s Law
    pass  # Murphy effect handled in utils.execute_action
