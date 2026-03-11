# 🧠 AI Quest — Classic AI Problems Game
### Interactive Visualization of 5 Classic Artificial Intelligence Problems

---

## 🚀 Quick Start

### Option 1 — Python Launcher (Recommended)
```bash
cd AI_Game_Project
python run.py
```
Opens automatically in your browser at http://localhost:8765

### Option 2 — Direct Browser
Just double-click `index.html` — works in Chrome, Firefox, Edge.

### Requirements
- Python 3.x (only for the launcher — no extra packages needed!)
- A modern browser (Chrome / Firefox / Edge)
- Internet connection (to load Google Fonts — optional, fallback fonts used otherwise)

---

## 🎮 Games Included

| # | Problem | Algorithm | Difficulty |
|---|---------|-----------|------------|
| 1 | 💧 Water Jug | BFS / State Space Search | ★★☆☆☆ |
| 2 | ♛ N-Queens | Backtracking + CSP | ★★★☆☆ |
| 3 | 🧩 8-Puzzle | A* with Manhattan Heuristic | ★★★★☆ |
| 4 | ⛵ Monks & Demons | BFS Constraint Search | ★★★☆☆ |
| 5 | 🤖 Vacuum World | Simple Reflex Agent | ★★☆☆☆ |

---

## 📁 Project Structure

```
AI_Game_Project/
├── run.py                  # Python launcher (starts local server)
├── index.html              # Main menu dashboard
├── water_jug.html          # Water Jug Problem
├── n_queen.html            # N-Queens Problem
├── puzzle8.html            # 8-Puzzle Problem
├── missionaries.html       # Missionaries & Cannibals
├── vacuum_world.html       # Vacuum World
└── README.md               # This file
```

---

## 🎯 How to Play Each Game

### 💧 Water Jug Problem
- Set Jug A capacity, Jug B capacity, and target amount
- **Manual**: Use action buttons (Fill, Empty, Pour) to reach the target
- **AI Solve**: BFS finds the shortest sequence of moves
- Watch states explored counter

### ♛ N-Queens Problem
- Choose board size (4–12)
- **Manual**: Click cells to place/remove queens (red = conflict)
- **AI Solve**: Backtracking animates step-by-step, showing placements and backtracks
- Browse all solutions with "Next Solution" button

### 🧩 8-Puzzle Problem
- Board is auto-shuffled to a solvable configuration
- **Manual**: Click adjacent tiles to slide them
- **AI Solve**: A* search finds the optimal solution with Manhattan distance heuristic
- Green tiles = in correct position

### ⛵ Monks & Demons
- Move groups across the river using the boat
- **Constraint**: Demons must never outnumber Monks on either bank
- **Manual**: Click move buttons to choose who crosses
- **AI Solve**: BFS explores all valid states and finds the 11-step solution

### 🤖 Vacuum World
- Grid fills with dirty cells based on your dirt % setting
- **Manual**: Use arrow keys or buttons to move the agent
- **Run Agent**: Reflex agent automatically sweeps the grid
- **Step**: Advance one action at a time
- Click cells to toggle dirt on/off

---

## 🧩 Algorithms Implemented

| Algorithm | Used In | Key Idea |
|-----------|---------|----------|
| **BFS** | Water Jug, M&C | Explore states level by level — guarantees shortest path |
| **Backtracking** | N-Queens | Try → Fail → Undo → Try next — systematic exhaustive search |
| **A* Search** | 8-Puzzle | f(n) = g(n) + h(n) — cost + Manhattan distance heuristic |
| **Simple Reflex** | Vacuum World | if dirty → clean; else → move — percept-based rule agent |

---

## 🎨 UI Features
- ✨ Neon cyberpunk dark theme with colour-coded games
- 🌊 Animated water wave in jug visualisation
- ⛵ Smooth boat animation in river crossing
- 📊 Real-time statistics (states explored, backtracks, moves)
- 📜 Step-by-step move log for every game
- ⚡ Adjustable AI animation speed
- 🖱️ Click-to-interact boards

---

*Built for the AI Lab — KIIT University*
