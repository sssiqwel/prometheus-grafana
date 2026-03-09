from prometheus_client import start_http_server, Gauge
import random
import time

cpu_temp = Gauge('cpu_temperature', 'CPU Temperature in Celsius')

def main():
    start_http_server(8001)
    while True:
        cpu_temp.set(random.uniform(30, 85))
        time.sleep(2)

if __name__ == '__main__':
    main()
