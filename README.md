# 🚗 Vehicle Rental System

A console-based vehicle rental application built in Python, demonstrating core Object-Oriented Programming principles including inheritance, method overriding, and polymorphism.

## Features

- **OOP Design** — Base `Vehicle` class with derived `Car` and `Bike` classes, each with distinct attributes and pricing logic
- **Dynamic Brand & Model Selection** — Nested dictionaries covering 10+ real-world car and bike brands with multiple models each
- **Interactive Rental Flow** — Users select vehicle type, brand, model, and (for cars) seating capacity or (for bikes) engine CC
- **Rental Price Calculation** — Automatically calculates total rental cost based on vehicle type and number of days
- **Input Validation** — Robust exception handling and range validation to prevent invalid entries (out-of-range selections, non-numeric input, zero/negative days)

## Tech Stack

- **Language:** Python
- **Concepts Used:** Classes & Objects, Inheritance, Method Overriding, Polymorphism, Exception Handling

## Project Structure

```
vehicle-rental-system/
├── OOPS_PROJECT/
│   └── MINI_PROJECT.py    # Main application file
├── .gitignore
├── requirements.txt
└── README.md
```

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/BhanuprakashPullagura/vehicle-rental-system.git
   cd vehicle-rental-system
   ```

2. Run the application:
   ```bash
   python OOPS_PROJECT/MINI_PROJECT.py
   ```

   No external dependencies are required — the project uses only Python's built-in standard library.

## How It Works

1. Choose between **Car** or **Bike** rental
2. Select a brand from the displayed list
3. Select a model for that brand
4. Choose seating capacity (for cars) or engine CC (for bikes)
5. Enter the number of rental days
6. View the vehicle details and calculated rental price
   - Cars: ₹1000/day
   - Bikes: ₹500/day

## Class Design

- **Vehicle** (base class) — `brand`, `model`, `show_details()`
- **Car** (inherits Vehicle) — adds `seating_capacity`, overrides `show_details()`, adds `rental_price(days)`
- **Bike** (inherits Vehicle) — adds `engine_cc`, overrides `show_details()`, adds `rental_price(days)`

## Author

**Bhanu Prakash Pullagura**
[GitHub](https://github.com/BhanuprakashPullagura) | [LinkedIn](https://linkedin.com/in/bhanuprakash1505)
