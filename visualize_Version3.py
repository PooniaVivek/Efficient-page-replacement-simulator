import matplotlib.pyplot as plt

def plot_page_faults(algorithm_names, faults):
    plt.figure(figsize=(8,6))
    plt.bar(algorithm_names, faults, color=['royalblue','mediumseagreen','darkorange'])
    plt.xlabel('Algorithm')
    plt.ylabel('Number of Page Faults')
    plt.title('Page Faults by Algorithm')
    for i, val in enumerate(faults):
        plt.text(i, val + 0.2, str(val), ha='center')
    plt.tight_layout()
    plt.show()

def show_simulation_steps(steps):
    print("\nStep-by-step Simulation:")
    print("Step | Page | Frame State        | Page Fault")
    print("-----|------|--------------------|-----------")
    for idx, step in enumerate(steps, 1):
        frames_display = " ".join(str(p) for p in step["frames"])
        fault_display = "FAULT!" if step["fault"] else ""
        print(f"{idx:>4} | {step['page']:>4} | {frames_display:<18} | {fault_display}")