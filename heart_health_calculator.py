import tkinter as tk
from tkinter import ttk, messagebox


def calculate_risk():

    try:
        age = int(age_entry.get())
        systolic = int(bp_entry.get())
        cholesterol = int(cholesterol_entry.get())
        heart_rate = int(heart_rate_entry.get())

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numbers in all numeric fields."
        )
        return

    if age <= 0 or age > 120:
        messagebox.showerror(
            "Invalid Age",
            "Please enter a valid age."
        )
        return

    if systolic <= 0:
        messagebox.showerror(
            "Invalid Blood Pressure",
            "Please enter a valid systolic blood pressure."
        )
        return

    if cholesterol <= 0:
        messagebox.showerror(
            "Invalid Cholesterol",
            "Please enter a valid cholesterol value."
        )
        return

    if heart_rate <= 0:
        messagebox.showerror(
            "Invalid Heart Rate",
            "Please enter a valid heart rate."
        )
        return

    risk_points = 0

    # Age
    if age >= 65:
        risk_points += 2
    elif age >= 45:
        risk_points += 1

    # Blood pressure
    if systolic >= 140:
        risk_points += 2
    elif systolic >= 130:
        risk_points += 1

    # Cholesterol
    if cholesterol >= 240:
        risk_points += 2
    elif cholesterol >= 200:
        risk_points += 1

    # Smoking
    if smoking_var.get() == "Yes":
        risk_points += 2

    # Diabetes
    if diabetes_var.get() == "Yes":
        risk_points += 2

    # Family history
    if family_history_var.get() == "Yes":
        risk_points += 1

    # Physical activity
    if activity_var.get() == "Low":
        risk_points += 1

    # Heart rate
    if heart_rate >= 100:
        risk_points += 1


    if risk_points <= 2:
        result = "LOWER ESTIMATED RISK"
        message = (
            "The entered factors produced a lower score "
            "in this educational calculator."
        )

    elif risk_points <= 5:
        result = "MODERATE ESTIMATED RISK"
        message = (
            "The entered factors produced a moderate score "
            "in this educational calculator."
        )

    else:
        result = "HIGHER ESTIMATED RISK"
        message = (
            "The entered factors produced a higher score "
            "in this educational calculator."
        )

    score_label.config(
        text=f"Risk Score: {risk_points}"
    )

    result_label.config(
        text=result
    )

    message_label.config(
        text=message
    )


def clear_form():

    age_entry.delete(0, tk.END)
    bp_entry.delete(0, tk.END)
    cholesterol_entry.delete(0, tk.END)
    heart_rate_entry.delete(0, tk.END)

    smoking_var.set("No")
    diabetes_var.set("No")
    family_history_var.set("No")
    activity_var.set("Moderate")

    score_label.config(
        text="Risk Score: --"
    )

    result_label.config(
        text="Enter information"
    )

    message_label.config(
        text=""
    )

    age_entry.focus()


window = tk.Tk()

window.title(
    "Heart Health Risk Calculator"
)

window.state(
    "zoomed"
)

window.minsize(
    850,
    650
)

window.configure(
    bg="#f4f6f8"
)


header = tk.Frame(
    window,
    bg="#172554",
    height=100
)

header.pack(
    fill="x"
)

header.pack_propagate(False)


title = tk.Label(
    header,
    text="HEART HEALTH RISK CALCULATOR",
    font=("Arial", 26, "bold"),
    bg="#172554",
    fg="white"
)

title.pack(
    pady=(18, 3)
)


subtitle = tk.Label(
    header,
    text="Educational Python + Tkinter Project",
    font=("Arial", 11),
    bg="#172554",
    fg="#dbeafe"
)

subtitle.pack()

main_frame = tk.Frame(
    window,
    bg="#f4f6f8"
)

main_frame.pack(
    fill="both",
    expand=True,
    padx=40,
    pady=25
)


input_card = tk.LabelFrame(
    main_frame,
    text=" Patient Information ",
    font=("Arial", 14, "bold"),
    bg="white",
    padx=30,
    pady=20
)

input_card.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(0, 15)
)


tk.Label(
    input_card,
    text="Age",
    font=("Arial", 11, "bold"),
    bg="white"
).pack(
    anchor="w"
)

age_entry = tk.Entry(
    input_card,
    font=("Arial", 12),
    width=35
)

age_entry.pack(
    pady=(4, 12),
    ipady=6
)


tk.Label(
    input_card,
    text="Systolic Blood Pressure (mmHg)",
    font=("Arial", 11, "bold"),
    bg="white"
).pack(
    anchor="w"
)

bp_entry = tk.Entry(
    input_card,
    font=("Arial", 12),
    width=35
)

bp_entry.pack(
    pady=(4, 12),
    ipady=6
)


tk.Label(
    input_card,
    text="Total Cholesterol (mg/dL)",
    font=("Arial", 11, "bold"),
    bg="white"
).pack(
    anchor="w"
)

cholesterol_entry = tk.Entry(
    input_card,
    font=("Arial", 12),
    width=35
)

cholesterol_entry.pack(
    pady=(4, 12),
    ipady=6
)


tk.Label(
    input_card,
    text="Resting Heart Rate (BPM)",
    font=("Arial", 11, "bold"),
    bg="white"
).pack(
    anchor="w"
)

heart_rate_entry = tk.Entry(
    input_card,
    font=("Arial", 12),
    width=35
)

heart_rate_entry.pack(
    pady=(4, 12),
    ipady=6
)

tk.Label(
    input_card,
    text="Smoking",
    font=("Arial", 11, "bold"),
    bg="white"
).pack(
    anchor="w"
)

smoking_var = tk.StringVar(
    value="No"
)

smoking_combo = ttk.Combobox(
    input_card,
    textvariable=smoking_var,
    values=["Yes", "No"],
    state="readonly",
    width=32
)

smoking_combo.pack(
    pady=(4, 12),
    ipady=4
)


tk.Label(
    input_card,
    text="Diabetes",
    font=("Arial", 11, "bold"),
    bg="white"
).pack(
    anchor="w"
)

diabetes_var = tk.StringVar(
    value="No"
)

diabetes_combo = ttk.Combobox(
    input_card,
    textvariable=diabetes_var,
    values=["Yes", "No"],
    state="readonly",
    width=32
)

diabetes_combo.pack(
    pady=(4, 12),
    ipady=4
)


tk.Label(
    input_card,
    text="Family History of Heart Disease",
    font=("Arial", 11, "bold"),
    bg="white"
).pack(
    anchor="w"
)

family_history_var = tk.StringVar(
    value="No"
)

family_combo = ttk.Combobox(
    input_card,
    textvariable=family_history_var,
    values=["Yes", "No"],
    state="readonly",
    width=32
)

family_combo.pack(
    pady=(4, 12),
    ipady=4
)


tk.Label(
    input_card,
    text="Physical Activity",
    font=("Arial", 11, "bold"),
    bg="white"
).pack(
    anchor="w"
)

activity_var = tk.StringVar(
    value="Moderate"
)

activity_combo = ttk.Combobox(
    input_card,
    textvariable=activity_var,
    values=[
        "Low",
        "Moderate",
        "High"
    ],
    state="readonly",
    width=32
)

activity_combo.pack(
    pady=(4, 15),
    ipady=4
)


button_frame = tk.Frame(
    input_card,
    bg="white"
)

button_frame.pack(
    pady=5
)


calculate_button = tk.Button(
    button_frame,
    text="Calculate Risk",
    font=("Arial", 12, "bold"),
    bg="#2563eb",
    fg="white",
    width=17,
    bd=0,
    cursor="hand2",
    command=calculate_risk
)

calculate_button.grid(
    row=0,
    column=0,
    padx=5,
    ipady=8
)


clear_button = tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 12),
    bg="#64748b",
    fg="white",
    width=12,
    bd=0,
    cursor="hand2",
    command=clear_form
)

clear_button.grid(
    row=0,
    column=1,
    padx=5,
    ipady=8
)


result_card = tk.LabelFrame(
    main_frame,
    text=" Result ",
    font=("Arial", 14, "bold"),
    bg="white",
    padx=30,
    pady=30
)

result_card.pack(
    side="right",
    fill="both",
    expand=True,
    padx=(15, 0)
)


tk.Label(
    result_card,
    text="EDUCATIONAL RISK RESULT",
    font=("Arial", 12, "bold"),
    bg="white",
    fg="#64748b"
).pack(
    pady=(40, 10)
)


score_label = tk.Label(
    result_card,
    text="Risk Score: --",
    font=("Arial", 25, "bold"),
    bg="white",
    fg="#2563eb"
)

score_label.pack(
    pady=15
)


result_label = tk.Label(
    result_card,
    text="Enter information",
    font=("Arial", 20, "bold"),
    bg="white",
    fg="#172554",
    wraplength=400
)

result_label.pack(
    pady=20
)


message_label = tk.Label(
    result_card,
    text="",
    font=("Arial", 11),
    bg="white",
    fg="#475569",
    wraplength=450,
    justify="center"
)

message_label.pack(
    padx=30,
    pady=15
)


warning_label = tk.Label(
    result_card,
    text=(
        "IMPORTANT\n\n"
        "This program is an educational programming project. "
        "It is NOT a medical diagnostic or heart-attack prediction tool. "
        "The score is based on simplified example rules and should not "
        "be used to make healthcare decisions."
    ),
    font=("Arial", 10),
    bg="white",
    fg="#7f1d1d",
    wraplength=450,
    justify="center"
)

warning_label.pack(
    padx=25,
    pady=30
)


footer = tk.Label(
    window,
    text="Made by Kamash Baloch • Diljan Baloch",
    font=("Arial", 10, "italic"),
    bg="#172554",
    fg="white"
)

footer.pack(
    fill="x",
    ipady=8
)

window.bind(
    "<Return>",
    lambda event: calculate_risk()
)

window.bind(
    "<Escape>",
    lambda event: clear_form()
)


age_entry.focus()

window.mainloop()