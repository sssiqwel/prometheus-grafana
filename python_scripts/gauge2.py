from prometheus_client import start_http_server, Gauge
import random
import time

memory_usage = Gauge('memory_usage_percent', 'Memory usage percentage')

def main():
    start_http_server(8002)
    while True:
        memory_usage.set(random.uniform(20, 95))
        time.sleep(3)

if __name__ == '__main__':
    main()
