# Sum Calculator

A lightweight desktop application for tracking daily sales, managing individual transactions, and calculating shift totals.

Built with Python and Tkinter, this application provides a simple graphical interface that makes recording and managing amounts quick and easy.

## Features

- **Add Amounts:** Add new amounts using the button or simply press `Enter`.
- **Live Total:** Automatically calculates and displays the current total.
- **Transaction History:** View all recorded amounts in the current session.
- **Edit Entries:** Select and modify previously added amounts.
- **Delete Entries:** Remove individual amounts from the history.
- **Shift Reset:** Clear the current total and history when starting a new shift.
- **Automatic Data Persistence:** Saves the current total and transaction history to a JSON file.
- **Data Recovery:** Restores saved information when the application starts again.
- **Error Handling:** Displays appropriate messages for invalid inputs and missing selections.
- **Simple GUI:** Designed to be easy to use, even for non-technical users.

## Built With

- **Python** — Core programming language
- **Tkinter** — Graphical User Interface
- **JSON** — Data storage
- **OS** — File existence and system operations

## Getting Started

### Requirements

- Python 3.x
- Tkinter (usually included with standard Python installations)

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Yovex-code/sum-calculator.git
   ```

2. Navigate to the project directory:

   ```bash
   cd sum-calculator
   ```

3. Run the application:

   ```bash
   python sum_calculator.py
   ```

## Data Storage

The application automatically creates a `data.json` file to store:

- Transaction history
- Current total

Saved data is loaded automatically when the application starts, allowing the user to continue from the previous session.

## Future Improvements

- Export transaction records to Excel and JSON.
- Maintain historical records for multiple days and shifts.
- Generate daily and monthly sales reports.
- Improve the graphical interface and user experience.

## Project Purpose

This project was developed as a practical desktop utility for simplifying daily sales calculations and transaction management.

The main goal was to create a lightweight, straightforward tool that reduces manual calculations and makes shift-based sales tracking easier.

---

**Created by [Alireza Yousefvand](https://github.com/Yovex-code)**

*Keep Learning. Keep Building.*