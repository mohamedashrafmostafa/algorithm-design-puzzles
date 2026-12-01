<div align="center">

# 🧩 Algorithm Design Puzzles

**EED461: Design and Analysis of Algorithms — 2026/2027**
Ain Shams University · Faculty of Engineering · Computer Engineering and Software Systems Program

![Python 3](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![University](https://img.shields.io/badge/Ain%20Shams%20University-Faculty%20of%20Engineering-0b3d91)
![Course](https://img.shields.io/badge/Course-EED461-orange)

</div>

---

## 📖 Project Overview

This repository contains our group solutions to eight classic algorithm-design puzzles. Each puzzle must be solved with a **specific algorithmic paradigm** (Greedy, Brute Force, Decrease and Conquer, Iterative Improvement, Dynamic Programming, Divide and Conquer).

> **Core rule:** every task must strictly use its assigned paradigm, even when another paradigm would be more natural or efficient.

| Task                             | Summary                                                                                                                                                                                           |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1. Coin Removal**              | A row of heads/tails coins. Removing a heads-up coin flips its _original_ immediate neighbors (gaps do not close). Decide if the row can be cleared and return a valid removal sequence.          |
| **2. Domino Tiling**             | Tile an `n x n` board (`2 <= n <= 8`) missing two opposite-colored squares with non-overlapping `2 x 1` dominoes.                                                                                 |
| **3. Security Switches**         | Turn off `n` initially-on switches in the minimum number of moves. The rightmost switch can always be toggled; any other only if its right neighbor is on and all farther-right switches are off. |
| **4. Point Coloring**            | Color `n` distinct 2D points black/white so every horizontal and vertical line has equal counts of both colors, or counts differing by at most 1.                                                 |
| **5. King Arthur's Round Table** | Seat `n > 2` knights around a circular table with no adjacent enemies, given mutual friendships where each knight is friends with at least `n / 2` knights.                                       |
| **6. Killing Squares**           | Remove the minimum number of toothpicks from an `n x n` grid so the perimeter of every square of every size is broken.                                                                            |
| **7. Poisoned Wine**             | Identify 1 poisoned barrel out of 1,000 within 5 weeks (poison kills in exactly 30 days). Analyze both 10 and 8 testers and produce a test schedule and decoder.                                  |
| **8. Colored Tromino Tiling**    | Tile a `2^n x 2^n` board (`n > 1`) with one missing square using right L-trominoes in 3 colors so that no edge-adjacent trominoes share a color.                                                  |

---

## 🗂️ Repository Structure

```text
algorithm-design-puzzles/
├── Task1.py        # Coin Removal            (Greedy)
├── Task2.py        # Domino Tiling           (Brute Force)
├── Task3.py        # Security Switches       (Decrease and Conquer)
├── Task4.py        # Point Coloring          (Iterative Improvement)
├── Task5.py        # King Arthur's Table     (Dynamic Programming)
├── Task6.py        # Killing Squares         (Dynamic Programming)
├── Task7.py        # Poisoned Wine           (Divide and Conquer)
├── Task8.py        # Colored Tromino Tiling  (Divide and Conquer)
├── tests/          # Test inputs for each task
└── README.md
```

---

## 👥 Team Members & Responsibilities

| #   | Name                    | Student ID | Assigned Task(s) |
| --- | ----------------------- | ---------- | ---------------- |
| 1   | Amr Ahmed Nagy          | 2300162    | 2, 7             |
| 2   | Mohamed Ashraf Mohamed  | 2300475    | 1, 4             |
| 3   | Omar Ahmed Morshed      | 2300131    | 6                |
| 4   | Ali Ahmed Ayman         | 2300346    | 5                |
| 5   | Wesam Ayman AbdElFattah | 2300627    | 3                |
| 6   | Omar Ahmed Mohamed      | 2300164    | 8                |

---

## 📎 Deliverables & Links

| Deliverable          | Link                                                             |
| -------------------- | ---------------------------------------------------------------- |
| 💻 GitHub Repository | https://github.com/mohamedashrafmostafa/algorithm-design-puzzles |
