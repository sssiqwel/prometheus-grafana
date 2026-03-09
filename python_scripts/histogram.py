from prometheus_client import start_http_server, Histogram
import random
import time

request_duration = Histogram('http_request_duration_seconds', 
                            'HTTP request duration in seconds',
                            buckets=[0.1, 0.25, 0.5, 1, 2.5, 5, 10])

def main():
    start_http_server(8020)
    print("Histogram metrics server started on port 8020")
    
    while True:
        duration = random.uniform(0.01, 3.0)
        request_duration.observe(duration)
        print(f"Request duration: {duration:.3f}s")
        time.sleep(1)

if __name__ == '__main__':
    main()
