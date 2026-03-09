from prometheus_client import start_http_server, Counter
import random
import time

requests_by_method = Counter('http_requests_by_method', 'Requests by HTTP method', ['method', 'endpoint'])

def main():
    start_http_server(8011)
    methods = ['GET', 'POST', 'PUT', 'DELETE']
    endpoints = ['/api/users', '/api/posts', '/api/comments']
    
    while True:
        method = random.choice(methods)
        endpoint = random.choice(endpoints)
        requests_by_method.labels(method=method, endpoint=endpoint).inc()
        time.sleep(0.5)

if __name__ == '__main__':
    main()
