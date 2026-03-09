from prometheus_client import start_http_server, Gauge
import random
import time

disk_space = Gauge('disk_space_available_gb', 'Available disk space in GB')

def main():
    start_http_server(8004)
    while True:
        disk_space.set(random.uniform(10, 100))
        time.sleep(5)

if __name__ == '__main__':
    main()
