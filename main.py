import random
import string
import uuid
from datetime import datetime

from fastapi import FastAPI

app = FastAPI(title="FastAPI Hello")


@app.get("/")
def root():
    return {"status": "ok"}


@app.get("/api/test")
def test():
    return {
        "id": str(uuid.uuid4()),
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "message": random.choice([
            "Hello from ATA Builders Lab!",
            "Your API is working great.",
            "Random response incoming.",
            "FastAPI says hi.",
        ]),
        "number": random.randint(1, 1000),
        "token": "".join(random.choices(string.ascii_letters + string.digits, k=16)),
        "flag": random.choice([True, False]),
    }
