from prometheus_client import start_http_server, Gauge
import random
import time

online_users = Gauge('online_users', 'Number of users currently online')

def main():
    start_http_server(8003)
    while True:
        online_users.set(random.randint(100, 1000))
        time.sleep(4)

if __name__ == '__main__':
    main()
