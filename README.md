# 🛡️ Cybersecurity Threat Detection System

A real-time **Cybersecurity Threat Detection System** built using **Python, Machine Learning, and Network Packet Sniffing**.  
This project monitors live network traffic, detects potential cyber threats, logs all packets automatically, and visualizes network behavior through a graphical dashboard.

---

## 📌 Project Overview

Cyber threats such as malware, suspicious traffic, and abnormal network behavior are increasing rapidly.  
This project aims to **detect threats in real time** by analyzing network packets and classifying them using a **Machine Learning model**.

The system includes:
- Real packet sniffing using **Scapy**
- Machine Learning–based threat detection
- GUI-based monitoring system
- Automatic CSV logging
- Live traffic visualization dashboard

---

## 🚀 Features

🔍 **Real-Time Network Monitoring**  
- Captures live network packets using Scapy  
- Extracts important packet-level features  

🧠 **Machine Learning Threat Detection**  
- Trained ML model to classify traffic as:
  - Normal  
  - Suspicious / Threat  

📊 **Live Dashboard**  
- GUI built using Tkinter  
- Traffic trends visualized using Matplotlib  
- Packet count over time graph  

📝 **Automatic CSV Logging**  
- All captured traffic is saved in CSV format  
- Useful for analysis, audits, and reports  

🔔 **Real-Time Alerts**  
- Flags suspicious packets instantly in the GUI  

---

## 🛠️ Technologies Used

- **Python**
- **Scapy** (Packet Sniffing)
- **Pandas & NumPy**
- **Scikit-learn** (Machine Learning)
- **Tkinter** (GUI)
- **Matplotlib** (Dashboard & Charts)

---

## 📂 Project Structure

Cybersecurity_Threat_Detection/
│
├── train_model.py # ML model training
├── gui_sniffer_windows.py # GUI + real packet sniffing
├── threat_model.pkl # Trained ML model
│
├── logs/
│ └── traffic_log.csv # Automatically generated traffic log
│
├── requirements.txt
└── README.md

yaml
Copy code

---

## ⚙️ Installation & Setup

### 1️⃣ Install Python Packages
```bash
pip install scapy pandas numpy scikit-learn matplotlib
⚠️ Windows Users
Install Npcap (required for packet sniffing):
https://nmap.org/npcap/
✔ Select “Install Npcap in WinPcap compatibility mode”

▶️ How to Run the Project
Step 1: Train the ML Model
bash
Copy code
python train_model.py
Output:

Copy code
✅ Threat Detection Model Trained & Saved Successfully
Step 2: Run the GUI Packet Sniffer
bash
Copy code
python gui_sniffer_windows.py
✔ GUI window opens
✔ Live packets captured
✔ CSV logging starts automatically
✔ Dashboard updates in real time

📈 Dashboard Preview
Displays number of packets over time

Highlights suspicious traffic

Updates automatically during sniffing

📄 Output Files
logs/traffic_log.csv

Contains:

Source IP

Destination IP

Protocol

Packet length

Threat prediction

🎯 Skills Learned
Cybersecurity fundamentals

Network packet analysis

Real-time traffic monitoring

Machine Learning for threat detection

Python GUI development

Data visualization

Logging & monitoring systems

🧪 Use Cases
Cybersecurity learning & research

Academic projects (Major / Minor)

Network behavior analysis

Threat detection demonstration

Resume & portfolio project

🏁 Conclusion
This project demonstrates how machine learning and real-time packet sniffing can be combined to build an effective cybersecurity monitoring system.
It is suitable for beginners to intermediate learners and can be extended further with advanced threat models and alert systems.

👩‍💻 Author
Lakshita Sharma
Cybersecurity & Full Stack Enthusiast

yaml
Copy code

---

If you want next:
- 🔹 **Viva questions & answers**
- 🔹 **Project report (PDF / Word)**
- 🔹 **GitHub description + tags**
- 🔹 **Resume-ready project explanation**

Just tell me 👍