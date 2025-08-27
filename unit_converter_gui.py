import tkinter as tk
from tkinter import ttk, messagebox
import requests

# -------- Length Converter --------
def length_converter():
    try:
        meters = float(entry_length.get())
        km = meters / 1000
        cm = meters * 100
        miles = meters * 0.000621371
        result_length.set(f"{meters} m = {km:.3f} km | {cm:.2f} cm | {miles:.4f} miles")
    except:
        messagebox.showerror("Error", "Please enter a valid number for Length!")

# -------- Temperature Converter --------
def temperature_converter():
    try:
        celsius = float(entry_temp.get())
        f = (celsius * 9/5) + 32
        k = celsius + 273.15
        result_temp.set(f"{celsius}°C = {f:.2f}°F | {k:.2f} K")
    except:
        messagebox.showerror("Error", "Please enter a valid number for Temperature!")

# -------- Currency Converter (Live API) --------
def currency_converter():
    try:
        amount = float(entry_currency.get())
        url = "https://api.exchangerate.host/latest?base=INR"
        response = requests.get(url).json()
        usd_rate = response['rates']['USD']
        eur_rate = response['rates']['EUR']
        result_currency.set(f"₹{amount} = ${amount*usd_rate:.2f} USD | €{amount*eur_rate:.2f} EUR")
    except:
        messagebox.showerror("Error", "Unable to fetch live rates! Check Internet.")

# -------- Main Window --------
root = tk.Tk()
root.title("Unit Converter")
root.geometry("500x400")
root.resizable(False, False)

notebook = ttk.Notebook(root)
notebook.pack(pady=10, expand=True)

# ---- Length Tab ----
frame_length = ttk.Frame(notebook, width=500, height=300)
frame_length.pack(fill="both", expand=True)
notebook.add(frame_length, text="Length")

tk.Label(frame_length, text="Enter value in meters:", font=("Arial", 12)).pack(pady=10)
entry_length = tk.Entry(frame_length, font=("Arial", 12))
entry_length.pack()
btn_length = tk.Button(frame_length, text="Convert", command=length_converter)
btn_length.pack(pady=5)
result_length = tk.StringVar()
tk.Label(frame_length, textvariable=result_length, font=("Arial", 12), fg="blue").pack(pady=10)

# ---- Temperature Tab ----
frame_temp = ttk.Frame(notebook, width=500, height=300)
frame_temp.pack(fill="both", expand=True)
notebook.add(frame_temp, text="Temperature")

tk.Label(frame_temp, text="Enter temperature in Celsius:", font=("Arial", 12)).pack(pady=10)
entry_temp = tk.Entry(frame_temp, font=("Arial", 12))
entry_temp.pack()
btn_temp = tk.Button(frame_temp, text="Convert", command=temperature_converter)
btn_temp.pack(pady=5)
result_temp = tk.StringVar()
tk.Label(frame_temp, textvariable=result_temp, font=("Arial", 12), fg="green").pack(pady=10)

# ---- Currency Tab ----
frame_currency = ttk.Frame(notebook, width=500, height=300)
frame_currency.pack(fill="both", expand=True)
notebook.add(frame_currency, text="Currency")

tk.Label(frame_currency, text="Enter amount in INR:", font=("Arial", 12)).pack(pady=10)
entry_currency = tk.Entry(frame_currency, font=("Arial", 12))
entry_currency.pack()
btn_currency = tk.Button(frame_currency, text="Convert", command=currency_converter)
btn_currency.pack(pady=5)
result_currency = tk.StringVar()
tk.Label(frame_currency, textvariable=result_currency, font=("Arial", 12), fg="purple").pack(pady=10)

root.mainloop()
