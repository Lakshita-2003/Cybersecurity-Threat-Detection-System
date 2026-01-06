import tkinter as tk
from tkinter import ttk
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import seaborn as sns
from scapy.all import sniff, IP, TCP, UDP, conf
import pickle
import os
from datetime import datetime

# Fix Layer 2 issue on Windows
conf.L2socket = conf.L3socket

# Load ML model
with open("model/threat_model.pkl", "rb") as f:
    model = pickle.load(f)

# Create logs folder if not exists
os.makedirs("logs", exist_ok=True)
log_file = "logs/traffic_log.csv"

# Initialize log CSV
if not os.path.isfile(log_file):
    df_init = pd.DataFrame(columns=['timestamp','packet_size','protocol','duration','threat'])
    df_init.to_csv(log_file, index=False)

# GUI Setup
root = tk.Tk()
root.title("Cybersecurity Threat Detection System")
root.geometry("700x550")

gui_text = tk.StringVar()
label = ttk.Label(root, textvariable=gui_text, font=("Arial", 12))
label.pack(pady=20)

# Dashboard Figure
fig, ax = plt.subplots(figsize=(6,3))
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack()

# Data storage for dashboard
traffic_data = pd.DataFrame(columns=['timestamp','packet_size','protocol','duration','threat'])

# Function to process each packet
def process_packet(pkt):
    global traffic_data

    # Extract packet info
    packet_size = len(pkt)
    protocol = 1 if TCP in pkt else 2 if UDP in pkt else 0
    duration = 0.1  # Placeholder, can be improved

    # ML prediction
    features = pd.DataFrame([[packet_size, protocol, duration]],
                            columns=['packet_size','protocol','duration'])
    prediction = model.predict(features)[0]

    # Timestamp
    ts = datetime.now().strftime("%H:%M:%S")

    # Update traffic_data
    new_row = pd.DataFrame([{
        'timestamp': ts,
        'packet_size': packet_size,
        'protocol': protocol,
        'duration': duration,
        'threat': prediction
    }])
    traffic_data = pd.concat([traffic_data, new_row], ignore_index=True)

    # Append to CSV
    new_row.to_csv(log_file, mode='a', header=False, index=False)

    # Update GUI text
    status = "🚨 MALICIOUS!" if prediction==1 else "✅ Safe"
    gui_text.set(f"{ts} | Size: {packet_size}, Protocol: {protocol}, Threat: {status}")

    # Update dashboard
    update_dashboard()

# Update dashboard
def update_dashboard():
    global traffic_data
    ax.clear()
    if not traffic_data.empty:
        counts_malicious = traffic_data.groupby('timestamp')['threat'].sum()
        counts_safe = traffic_data.groupby('timestamp')['threat'].apply(lambda x: (x==0).sum())
        ax.plot(counts_malicious.index, counts_malicious.values, label='Malicious', color='red')
        ax.plot(counts_safe.index, counts_safe.values, label='Safe', color='green')
        ax.set_xticks(counts_malicious.index[::max(len(counts_malicious)//10,1)])
        ax.set_xticklabels(counts_malicious.index[::max(len(counts_malicious)//10,1)], rotation=45)
        ax.set_ylabel('Packet Count')
        ax.set_title("Safe vs Malicious Packets Over Time")
        ax.legend()
    canvas.draw()

# Start sniffing
def start_sniffing():
    sniff(prn=process_packet, store=0)

root.after(1000, start_sniffing)
root.mainloop()
