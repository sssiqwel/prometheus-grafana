from prometheus_client import start_http_server, Counter
import random
import time

api_requests = Counter('api_requests_total', 'API requests by service', ['service', 'version'])

def main():
    start_http_server(8013)
    services = ['auth', 'users', 'orders', 'products']
    versions = ['v1', 'v2']
    
    while True:
        service = random.choice(services)
        version = random.choice(versions)
        api_requests.labels(service=service, version=version).inc()
        time.sleep(random.uniform(0.1, 2))

if __name__ == '__main__':
    main()
