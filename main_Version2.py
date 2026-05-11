from page_algorithms import fifo, lru, optimal
from visualize import plot_page_faults, show_simulation_steps

def get_input():
    raw = input("\nEnter reference string (space separated numbers): ")
    try:
        reference = [int(x) for x in raw.strip().split()]
    except:
        print("Invalid input. Try again.")
        return get_input()
    try:
        frames = int(input("Enter number of frames: "))
    except:
        print("Invalid input. Try again.")
        return get_input()
    print("Choose algorithm:")
    print("1. FIFO")
    print("2. LRU")
    print("3. OPTIMAL")
    choice = input("Select 1/2/3 or leave blank for ALL: ").strip()
    return reference, frames, choice

def main():
    print("=== Efficient Page Replacement Simulator ===")

    reference, frames, choice = get_input()
    results = {}

    if choice in ("1", "fifo", "FIFO"):
        pf, steps = fifo(reference, frames)
        results['FIFO'] = (pf, steps)
    elif choice in ("2", "lru", "LRU"):
        pf, steps = lru(reference, frames)
        results['LRU'] = (pf, steps)
    elif choice in ("3", "optimal", "OPTIMAL"):
        pf, steps = optimal(reference, frames)
        results['OPTIMAL'] = (pf, steps)
    else:
        for key, func in [("FIFO", fifo), ("LRU", lru), ("OPTIMAL", optimal)]:
            pf, steps = func(reference, frames)
            results[key] = (pf, steps)

    for name, (faults, steps) in results.items():
        print(f"\n--- {name} ---")
        print(f"Total Page Faults: {faults}")
        show_simulation_steps(steps)

    if len(results) > 1:
        plot_page_faults(list(results.keys()), [results[k][0] for k in results])

if __name__ == "__main__":
    main()