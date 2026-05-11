# Efficient Page Replacement Simulator

A Python-based tool to simulate classic OS page replacement algorithms — FIFO, LRU, and OPTIMAL.  
Displays step-by-step state of frames and compares total page faults.  
Includes visualization using matplotlib.

## Usage

### 1. Clone the repository:
```bash
git clone https://github.com/Sparsshgpt/efficient-page-replacement-simulator.git
cd efficient-page-replacement-simulator
```

### 2. Install dependencies:
```bash
pip install -r requirements.txt
```

### 3. Run the simulator:
```bash
python main.py
```

### 4. Follow the CLI prompts:
- Input page reference string (e.g., `7 0 1 2 0 3 0 4 2 3 0 3 2`)
- Number of frames (e.g., `3`)
- Select algorithm (1 FIFO, 2 LRU, 3 OPTIMAL, or leave blank to run all)

You will see step-by-step frame states and a chart comparing algorithms.

## Project Structure

- `main.py` : CLI entry point and integration.
- `page_algorithms.py` : All algorithms coded modularly.
- `visualize.py` : Handles printing and charting.
- `requirements.txt` : Dependencies.

## Teamwork

- **Algorithms** — Separate module, easy for parallel development.
- **CLI/User Interface** — Modular, can be swapped for GUI as extension.
- **Visualization** — Can add enhancements (matplotlib, web UI, etc.)

---

Feel free to extend for more features!