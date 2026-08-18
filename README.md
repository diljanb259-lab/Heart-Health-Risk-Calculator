# Heart Health Risk Calculator

A simple educational heart health risk calculator built with Python and Tkinter.

The application allows users to enter several health-related factors and calculates a simplified educational risk score based on predefined rules.

## Disclaimer

This project is for educational and programming purposes only. It is not a medical diagnostic or heart-attack prediction tool and should not be used to make healthcare decisions.

## Features

* User-friendly Tkinter graphical interface
* Age input
* Systolic blood pressure input
* Total cholesterol input
* Resting heart rate input
* Smoking status
* Diabetes status
* Family history of heart disease
* Physical activity level
* Educational risk score
* Clear and reset form
* Enter key to calculate
* Escape key to clear the form
* Input validation and error messages

## Technologies Used

* Python 3
* Tkinter
* ttk
* Git
* GitHub

## Project Structure

```text
Heart-Health-Risk-Calculator/
|
├── heart_health_calculator.py
├── README.md
└── requirements.txt
```

## How to Run

### 1. Install Python

Make sure Python 3 is installed on your computer.

Check your Python version:

```bash
python --version
```

### 2. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Heart-Health-Risk-Calculator.git
```

### 3. Enter the Project Folder

```bash
cd Heart-Health-Risk-Calculator
```

### 4. Run the Application

```bash
python heart_health_calculator.py
```

## Risk Calculation

The application uses a simplified point-based system.

The calculator considers:

* Age
* Systolic blood pressure
* Total cholesterol
* Smoking
* Diabetes
* Family history
* Physical activity
* Resting heart rate

The final score is categorized as:

```text
0-2   -> LOWER ESTIMATED RISK
3-5   -> MODERATE ESTIMATED RISK
6+    -> HIGHER ESTIMATED RISK
```

These categories are part of the project's simplified educational rules and are not clinical assessments.

## Purpose

The main purpose of this project is to demonstrate:

* Python programming
* Tkinter GUI development
* Functions
* Conditional statements
* Input validation
* Variables and data handling
* Event-driven programming
* Basic Git and GitHub project management

## Medical Disclaimer

This software is an educational programming project. It does not provide medical advice, diagnosis, treatment, or prediction of heart attacks.

Do not use the calculated score to make healthcare decisions. For health concerns, consult a qualified healthcare professional.

## Authors

Kamash Baloch
Diljan Baloch

## License

This project is available for educational purposes.
