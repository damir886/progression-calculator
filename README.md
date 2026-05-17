# 📊 Arithmetic and Geometric Progression Calculator

A robust, interactive command-line (CLI) tool written in Python to generate progression sequences and perform key mathematical operations on them. 

This project handles both **Arithmetic** and **Geometric** progressions, featuring an optimized calculation block that prevents common runtime errors (like `IndexError`).

---

## 🚀 Features

- **Dynamic Sequence Generation:** Automatically generates and displays the first $n$ terms of your chosen progression.
- **Smart Operations Menu:** An interactive loop allows you to perform multiple calculations without restarting the program.
- **Safe Evaluation ($a_z$):** Finding a specific term uses pure mathematical formulas instead of list indexing. This means you can find the 100th term even if you only generated a 3-term sequence ($z > n$) without crashing the app!
- **Edge-case Warnings:** Alerts the user if they try to create a geometric progression starting with `0`.

---

## 🧮 Mathematical Formulas Used

The script accurately implements the following standard formulas:

### 1. Geometric Progression
- **Specific Term ($a_z$):** $$a_z = a_1 \cdot q^{z-1}$$
- **Sum of $n$ terms ($S_n$):** $$S_n = \frac{a_1 \cdot (q^n - 1)}{q - 1}$$

### 2. Arithmetic Progression
- **Specific Term ($a_z$):** $$a_z = a_1 + d \cdot (z - 1)$$
- **Sum of $n$ terms ($S_n$):** $$S_n = \frac{2a_1 + d \cdot (n - 1)}{2} \cdot n$$

---

## 💻 How to Run

1. Make sure you have **Python 3.x** installed.
2. Clone this repository or just download the script file.
3. Open your terminal/command prompt, navigate to the project folder, and run:
   ```bash
   python main.py
## 🛠️ Technologies Used
Language: Python 3.x
Concepts: Loops (while, for), Conditional Statements (if-elif-else), Dynamic Lists (.append()), Flow Control (break).