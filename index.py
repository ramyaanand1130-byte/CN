import socket
import time
import threading
import pandas as pd
import matplotlib.pyplot as plt
import random


def start_server(host="127.0.0.1", port=9999):
    server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server.bind((host, port))
    print(f" Gaming Server started on {host}:{port} (Simulating Online Game Environment)")
    while True:
        data, addr = server.recvfrom(1024)
        recv_time = time.time()
        
        server.sendto(f"ACK:{recv_time}".encode(), addr)

server_thread = threading.Thread(target=start_server, daemon=True)
server_thread.start()

time.sleep(1) 


SERVER_IP = "127.0.0.1"
PORT = 9999
PACKETS = 50
INTERVAL = 0.1  
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.settimeout(1)

latencies = []
losses = 0

print("\n Starting QoS Test for Online Gaming Traffic...\n")

for i in range(PACKETS):
    send_time = time.time()
    message = f"packet-{i}-{send_time}"
   
    time.sleep(random.uniform(0, 0.02))
    client.sendto(message.encode(), (SERVER_IP, PORT))
    try:
        data, _ = client.recvfrom(1024)
        recv_time = time.time()
        latency = (recv_time - send_time) * 1000  # Convert to ms
        latencies.append(latency)
        print(f"Packet {i}: {latency:.2f} ms")
    except socket.timeout:
        losses += 1
        print(f"Packet {i}: LOST")
    time.sleep(INTERVAL)

client.close()


if latencies:
    avg_latency = sum(latencies) / len(latencies)
    jitter = sum(abs(latencies[i] - latencies[i - 1]) for i in range(1, len(latencies))) / (len(latencies) - 1)
else:
    avg_latency, jitter = 0, 0

packet_loss = (losses / PACKETS) * 100

print("\n QoS Analysis Results")
print("-------------------------------------------------")
print(f"Average Latency : {avg_latency:.2f} ms")
print(f"Jitter          : {jitter:.2f} ms")
print(f"Packet Loss     : {packet_loss:.2f}%")
print("-------------------------------------------------\n")


plt.figure(figsize=(8,4))
plt.plot(latencies, marker='o', linestyle='-', color='green', label="Latency (ms)")
plt.title("QoS Analysis for Online Gaming Traffic (SDG 8: Decent Work and Economic Growth)")
plt.xlabel("Packet Number")
plt.ylabel("Latency (ms)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()


df = pd.DataFrame({
    "Packet_No": list(range(1, len(latencies)+1)),
    "Latency_ms": latencies
})
df.head(10)


"""
This project supports SDG 8 – Decent Work and Economic Growth by:
1. Promoting technical skills in network performance analysis, coding, and data analytics.
2. Enabling research and innovation that improve the efficiency of online systems.
3. Supporting digital economy growth through enhanced gaming and network services.
4. Encouraging sustainable technological development and digital job creation.
"""
