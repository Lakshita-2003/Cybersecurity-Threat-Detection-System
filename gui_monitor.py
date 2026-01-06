import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import pandas as pd
import seaborn as sns
from scapy.all import sniff
import pickle
import random

# Load trained ML model
with open("model/threat_model.pkl", "rb") as f:
    model = pickle.load(f)

# Data storage for dashboard
traffic_data = pd.DataFrame(columns=['packet_size', 'protocol', 'duration', 'threat'])

# Tkinter GUI setup
root = tk.Tk()
root.title("Cybersecurity Threat Detection System")
root.geometry("600x500")

gui_text = tk.StringVar()
label = ttk.Label(root, textvariable=gui_text, font=("Arial", 12))
label.pack(pady=20)

# Dashboard Figure
fig, ax = plt.subplots(figsize=(5,3))
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack()

# Function to simulate or sniff packets
def monitor_packet():
    global traffic_data
    # Simulate packet
    packet_size = random.randint(100, 5000)
    protocol = random.choice([1, 2])
    duration = round(random.uniform(0.1, 3.0), 2)

    # Proper DataFrame for model
    features = pd.DataFrame([[packet_size, protocol, duration]], columns=['packet_size','protocol','duration'])
    prediction = model.predict(features)[0]

    # Update traffic data
    traffic_data = pd.concat([traffic_data, pd.DataFrame([{
        'packet_size': packet_size,
        'protocol': protocol,
        'duration': duration,
        'threat': prediction
    }])], ignore_index=True)

    # Update GUI
    status = "🚨 MALICIOUS!" if prediction == 1 else "✅ Safe"
    gui_text.set(f"Packet Size: {packet_size}, Protocol: {protocol}, Duration: {duration} → {status}")

    # Update dashboard
    ax.clear()
    if not traffic_data.empty:
        sns.countplot(data=traffic_data, x='threat', ax=ax)
        ax.set_title("Threat Count (0=Safe, 1=Malicious)")
    canvas.draw()

    # Schedule next packet monitoring
    root.after(2000, monitor_packet)  # 2 seconds interval

# Start monitoring
root.after(1000, monitor_packet)
root.mainloop()
