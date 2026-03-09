from prometheus_client import start_http_server, Counter
import time

requests_total = Counter('http_requests_total', 'Total HTTP requests')

def main():
    start_http_server(8010)
    while True:
        requests_total.inc()
        print(f"Total requests: {requests_total._value.get()}")
        time.sleep(1)

if __name__ == '__main__':
    main()
