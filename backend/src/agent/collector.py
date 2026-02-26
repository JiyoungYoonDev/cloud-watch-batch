import psutil
import requests
import time

def collect_metrics():
    metrics = {
        'cpu_usage': psutil.cpu_percent(interval=1),
        'memory_usage': psutil.virtual_memory().percent,
        'timestamp': time.strftime("%Y-%m-%d %H:%M:%S")
    }
    return metrics

while True:
    try:
        data = collect_metrics()
        response = requests.post("http://localhost:8000/metrics", json=data)
        print(f"Status: {response.status_code}, Data: {data}")
    except Exception as e:
        print(f"Error occurred: {e}")
    
    time.sleep(1)