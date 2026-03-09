from prometheus_client import start_http_server, Gauge
import random
import time
import sys

g = Gauge('random_value', 'Random value that changes over time')

def main(port):
    start_http_server(port)
    print(f"Prometheus metrics server started on port {port}")
    
    while True:
        g.set(random.random() * 100)
        print(f"Updated gauge value: {g._value.get()}")
        time.sleep(1)

if __name__ == '__main__':
    if len(sys.argv) > 1:
        port = int(sys.argv[1])
    else:
        port = 8000
    main(port)
