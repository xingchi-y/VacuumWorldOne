from agents import ReflexAgent, RandomAgent, MurphyReflexAgent, MurphyRandomAgent
from simulation import run_simulation

def main():
    agents = [
        ("ReflexAgent", ReflexAgent, False),
        ("RandomAgent", RandomAgent, False),
        ("MurphyReflexAgent", MurphyReflexAgent, True),
        ("MurphyRandomAgent", MurphyRandomAgent, True)
    ]
    dirt_cases = [1, 3, 5]
    trials = 100

    print("Vacuum World Simulation Results (average over", trials, "runs)")
    print("-" * 60)
    header = f"{'Agent Type':<20} {'1 Dirt':>10} {'3 Dirt':>10} {'5 Dirt':>10}"
    print(header)
    print("-" * 60)

    for name, agent_class, murphy in agents:
        results = []
        for dirt in dirt_cases:
            avg = run_simulation(agent_class, dirt, trials, murphy=murphy)
            results.append(avg)
        print(f"{name:<20} {results[0]:>10.2f} {results[1]:>10.2f} {results[2]:>10.2f}")


if __name__ == "__main__":
    main()
