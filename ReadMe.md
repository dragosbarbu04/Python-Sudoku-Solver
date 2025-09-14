# Python Sudoku Game with Visual Backtracking Solver

An interactive Sudoku game built with **Python** and **Pygame**. This project allows users to play a randomly generated Sudoku puzzle and includes a visualizer that demonstrates the backtracking algorithm as it solves the board in real-time.


---

## Features 📋

* **Interactive Gameplay:**
    * A new, valid Sudoku board is randomly generated each time you start the game.
    * Use the `Left Click` to select a cell and number keys to enter a temporary value.
    * Press `Enter` to confirm your input. The game provides immediate feedback, highlighting correct entries in green and incorrect ones in red.
    * Use `Backspace` or `Delete` to clear a value from a cell.
* **Visual Backtracking Solver:**
    * Press the `Spacebar` to watch the backtracking algorithm solve the entire board from its current state.
    * The visualizer highlights the algorithm's path, showing cells it tries (green) and cells it backtracks from (red).
* **Hint System:**
    * Press the `h` key to get a hint. The game will reveal a random, correct number in an empty cell on the board.

---

## How it Works 🧠

The project is split into two main components:

* **`sudoku.py`:** This file contains the main game loop and all the Pygame logic for drawing the board, handling user input, and managing the game's state. It generates a new puzzle by creating a valid solved board and then removing a random number of cells.
* **`solvingAlgorithm.py`:** This file contains the core logic for the backtracking solver. The `solve()` function recursively finds empty cells, tries valid numbers, and backtracks when it hits a dead end until a solution is found.

---

## Technologies Used 🛠️

* **Language:** Python 3
* **Library:** Pygame (for the graphical user interface and user interaction)

---

## Setup and Installation ⚙️

1.  **Prerequisites:** Ensure you have Python 3 installed.
2.  **Install Pygame:** You will need to install the Pygame library. Open your terminal or command prompt and run:
    ```bash
    pip install pygame
    ```

---

## How to Run ▶️

There are two ways to run this project:

* **To play the interactive Sudoku game:**
    ```bash
    python sudoku.py
    ```
    This will open the Pygame window where you can play the game.

* **To run the command-line solver:**
    ```bash
    python solvingAlgorithm.py
    ```
    This will generate a sample board in the terminal and print its solved state.