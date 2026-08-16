from fastapi import FastAPI, Request
import time

app = FastAPI()

storage = {}


@app.get("/")
def get_ip(request: Request, computer: str = None):
    ip = request.headers.get("X-Forwarded-For", request.client.host)
    ip = ip.split(",")[0].strip()  #первый IP

    response = {"ip": ip}

    if computer:
        ttl = 300
        storage[ip] = (computer, time.time() + ttl)
        response["computer"] = computer
        response["ttl"] = ttl

    return response