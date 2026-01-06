import pickle
import random
import time

# Load trained model
with open("model/threat_model.pkl", "rb") as f:
    model = pickle.load(f)

print("🔍 Cybersecurity Threat Detection System Started...")
print("📡 Monitoring Network Traffic...\n")

while True:
    # Simulated network packet data
    packet_size = random.randint(100, 5000)
    protocol = random.choice([1, 2])  # 1 = TCP, 2 = UDP
    duration = round(random.uniform(0.1, 3.0), 2)

    data = [[packet_size, protocol, duration]]
    prediction = model.predict(data)

    if prediction[0] == 1:
        print("🚨 ALERT: MALICIOUS ACTIVITY DETECTED!")
        print(f"Packet Size: {packet_size}, Protocol: {protocol}, Duration: {duration}\n")
    else:
        print("✅ Safe Traffic Detected")

    time.sleep(2)
