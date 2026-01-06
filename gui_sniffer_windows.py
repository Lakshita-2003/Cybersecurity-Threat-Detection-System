import tkinter as tk
from tkinter import ttk
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from scapy.all import sniff, TCP, UDP, conf
import pickle
import os
from datetime import datetime

# Windows fix (Layer 3 sniffing)
conf.L2socket = conf.L3socket

# Load trained ML model
with open("model/threat_model.pkl", "rb") as f:
    model = pickle.load(f)

# Create logs folder
os.makedirs("logs", exist_ok=True)
log_file = "logs/traffic_log.csv"

# Create CSV if not exists
if not os.path.exists(log_file):
    pd.DataFrame(columns=[
        "timestamp", "packet_size", "protocol", "duration", "threat"
    ]).to_csv(log_file, index=False)

# GUI setup
root = tk.Tk()
root.title("Cybersecurity Threat Detection System")
root.geometry("700x550")

status_text = tk.StringVar()
label = ttk.Label(root, textvariable=status_text, font=("Arial", 12))
label.pack(pady=15)

# Dashboard
fig, ax = plt.subplots(figsize=(6,3))
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack()

traffic_data = pd.DataFrame(columns=[
    "timestamp", "packet_size", "protocol", "duration", "threat"
])

def update_dashboard():
    ax.clear()
    if not traffic_data.empty:
        mal = traffic_data.groupby("timestamp")["threat"].sum()
        safe = traffic_data.groupby("timestamp")["threat"].apply(lambda x: (x==0).sum())
        ax.plot(mal.index, mal.values, label="Malicious")
        ax.plot(safe.index, safe.values, label="Safe")
        ax.legend()
        ax.set_title("Network Traffic Over Time")
        ax.set_ylabel("Packets")
    canvas.draw()

def process_packet(pkt):
    global traffic_data

    size = len(pkt)
    protocol = 1 if TCP in pkt else 2 if UDP in pkt else 0
    duration = 0.1

    features = pd.DataFrame([[size, protocol, duration]],
        columns=["packet_size", "protocol", "duration"])

    threat = model.predict(features)[0]
    ts = datetime.now().strftime("%H:%M:%S")

    row = {
        "timestamp": ts,
        "packet_size": size,
        "protocol": protocol,
        "duration": duration,
        "threat": threat
    }

    traffic_data = pd.concat([traffic_data, pd.DataFrame([row])], ignore_index=True)
    pd.DataFrame([row]).to_csv(log_file, mode="a", header=False, index=False)

    status = "🚨 MALICIOUS" if threat == 1 else "✅ SAFE"
    status_text.set(f"{ts} | Size: {size} | Protocol: {protocol} | {status}")

    update_dashboard()

def start_sniffing():
    sniff(prn=process_packet, store=False)

root.after(1000, start_sniffing)
root.mainloop()
