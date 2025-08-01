import random
import time
import paho.mqtt.client as mqtt
import matplotlib.pyplot as plt
from datetime import datetime

# MQTT Configuration (using public test broker)
BROKER = "test.mosquitto.org"
PORT = 1883
TOPIC_TEMP = "home/sensors/temperature"
TOPIC_ALERTS = "home/alerts/temperature"

# Temperature thresholds
MIN_TEMP = 18  # °C
MAX_TEMP = 25  # °C

# Data storage
temperature_data = []
timestamps = []

def simulate_sensor():
    """Generate realistic temperature readings"""
    base_temp = 20
    fluctuation = random.uniform(-3, 3)
    noise = random.uniform(-0.5, 0.5)
    return round(base_temp + fluctuation + noise, 1)

def on_connect(client, userdata, flags, rc):
    """Callback when connecting to MQTT broker"""
    if rc == 0:
        print("Connected to MQTT Broker!")
    else:
        print(f"Failed to connect, return code {rc}")

def publish_temperature(client):
    """Publish temperature and check thresholds"""
    temp = simulate_sensor()
    timestamp = datetime.now().strftime("%H:%M:%S")
    
    # Store data for visualization
    temperature_data.append(temp)
    timestamps.append(timestamp)
    
    # Publish temperature
    client.publish(TOPIC_TEMP, f"{temp},{timestamp}")
    print(f"Published: {temp}°C at {timestamp}")
    
    # Check thresholds
    if temp > MAX_TEMP:
        client.publish(TOPIC_ALERTS, f"High temperature alert: {temp}°C")
    elif temp < MIN_TEMP:
        client.publish(TOPIC_ALERTS, f"Low temperature alert: {temp}°C")
    
    return temp

def setup_mqtt():
    """Configure MQTT client"""
    client = mqtt.Client()
    client.on_connect = on_connect
    client.connect(BROKER, PORT)
    client.loop_start()
    return client

def plot_temperature():
    """Visualize temperature data"""
    plt.figure(figsize=(10, 5))
    plt.plot(timestamps, temperature_data, 'b-o')
    plt.axhline(y=MAX_TEMP, color='r', linestyle='--', label='Max Threshold')
    plt.axhline(y=MIN_TEMP, color='g', linestyle='--', label='Min Threshold')
    
    plt.title('Temperature Monitoring')
    plt.xlabel('Time')
    plt.ylabel('Temperature (°C)')
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.savefig('temperature_plot.png')
    print("Saved temperature plot to 'temperature_plot.png'")

def dashboard():
    """Simple text-based dashboard"""
    print("\n" + "="*50)
    print("IoT Temperature Monitoring Dashboard")
    print("="*50)
    print(f"Current Temperature: {temperature_data[-1]}°C")
    print(f"Min Threshold: {MIN_TEMP}°C | Max Threshold: {MAX_TEMP}°C")
    print(f"Data Points Collected: {len(temperature_data)}")
    print("="*50)

def main():
    client = setup_mqtt()
    
    try:
        while True:
            publish_temperature(client)
            dashboard()
            time.sleep(5)  # Read every 5 seconds
            
    except KeyboardInterrupt:
        print("\nMonitoring stopped")
        client.loop_stop()
        plot_temperature()

if __name__ == "__main__":
    main()