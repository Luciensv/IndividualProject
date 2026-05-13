import pandas as pd

path = "/Users/lil_loosh/PycharmProjects/PythonProject/2022 MLB Player Stats - Batting.csv"

# Replace with the actual filename in that directory
file_path = f"{path}/2022 mlb player stats.csv"

df = pd.read_csv("2022 MLB Player Stats - Batting.csv", encoding="latin1", sep=";")

# Preview structure
print(df.head())
print(df.columns)

import tkinter as tk
from tkinter import ttk

# Get second column name
col2 = df.columns[1]

# Unique values from column 2
options = df[col2].dropna().unique()

# Create window
root = tk.Tk()
root.title("MLB Player Stats Viewer")
root.geometry("1000x1000")

# Dropdown label
label = tk.Label(root, text=f"Select {col2}:")
label.pack(pady=5)

# Dropdown menu
selected_value = tk.StringVar()
dropdown = ttk.Combobox(root, textvariable=selected_value, values=list(options))
dropdown.pack(pady=5)

# Text box to display results
output = tk.Text(root, height=15, width=70)
output.pack(pady=10)


# Function to display row
def show_row(event=None):
    value = selected_value.get()

    # Filter dataframe
    result = df[df[col2] == value]

    # Clear previous output
    output.delete("1.0", tk.END)

    if not result.empty:
        # Display row neatly
        row = result.iloc[0]
        for col in df.columns:
            output.insert(tk.END, f"{col}: {row[col]}\n")
    else:
        output.insert(tk.END, "No matching data found.")


# Trigger when selection changes
dropdown.bind("<<ComboboxSelected>>", show_row)

# Run GUI
root.mainloop()