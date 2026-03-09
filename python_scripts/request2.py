from prometheus_client import start_http_server, Counter
import random
import time

errors_total = Counter('http_errors_total', 'Total HTTP errors', ['status_code'])

def main():
    start_http_server(8012)
    error_codes = [400, 401, 403, 404, 500, 502, 503]
    
    while True:
        if random.random() < 0.3:
            code = random.choice(error_codes)
            errors_total.labels(status_code=str(code)).inc()
        time.sleep(1)

if __name__ == '__main__':
    main()
