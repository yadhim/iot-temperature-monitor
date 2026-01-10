# 🌡️ IoT Temperature Monitoring System (Python & MQTT)

This project is a **Python-based IoT temperature monitoring system** that simulates sensor data, publishes it using the MQTT protocol, triggers alerts when temperature thresholds are exceeded, and visualizes the collected data using graphs.

It was developed as part of my **early learning journey in IoT, Python, and real-time data systems**, with guidance from my teacher.

---

## 🚀 Project Overview

The system simulates a temperature sensor and performs the following tasks:

- Generates realistic temperature readings
- Publishes data to an MQTT broker in real time
- Sends alerts when temperature exceeds safe limits
- Displays a simple text-based dashboard
- Visualizes temperature changes using Matplotlib

This project helped me understand **IoT architecture, message-based communication, and data visualization**.

---

## 🧠 Technologies Used

- **Python**
- **MQTT (Message Queuing Telemetry Transport)**
- **Paho MQTT Client**
- **Matplotlib**
- **Datetime & Random modules**

---

## 📡 MQTT Configuration

The project uses a public MQTT broker for testing:

- **Broker:** `test.mosquitto.org`
- **Port:** `1883`
- **Temperature Topic:** `home/sensors/temperature`
- **Alert Topic:** `home/alerts/temperature`

---

## 🌡️ Temperature Thresholds

| Type | Value |
|-----|------|
| Minimum Temperature | 18 °C |
| Maximum Temperature | 25 °C |

Alerts are published automatically when values go outside this range.

---

## 📊 Features

✔ Simulated temperature sensor  
✔ Real-time MQTT publishing  
✔ Threshold-based alerts  
✔ Text-based monitoring dashboard  
✔ Graphical temperature visualization  
✔ Clean and modular code structure  

---

## 🖥️ How It Works

1. The system simulates a temperature reading every 5 seconds.
2. Each reading is published to an MQTT topic.
3. The system checks whether the temperature exceeds safe limits.
4. Alerts are sent if thresholds are crossed.
5. Data is stored and visualized in a temperature graph when stopped.

---

## ▶️ How to Run the Project

### 1️⃣ Install dependencies
```bash
pip install paho-mqtt matplotlib
