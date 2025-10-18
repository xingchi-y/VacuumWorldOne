from environment import VacuumEnvironment
from utils import execute_action

def run_simulation(agent_class, dirt_count, trials=100, steps=50, murphy=False):
    # Run simulation for one agent type and given dirt count.
    total_score = 0
    for _ in range(trials):
        env = VacuumEnvironment(3, dirt_count)
        agent = agent_class()
        score = 0
        for _ in range(steps):
            if env.is_clean():
                score += 100 # if all clean, add 100
                break
            action = agent.act(env)
            score = execute_action(env, action, score, murphy)
        total_score += score
    avg_score = total_score / trials
    return avg_score
