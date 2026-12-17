from locust import HttpUser, task, between
import random

class MLUser(HttpUser):
    wait_time = between(0.1, 0.5)

    @task
    def predict(self):
        payload = {
            "f0": random.uniform(-2, 2), "f1": random.uniform(-2, 2),
            "f2": random.uniform(-2, 2), "f3": random.uniform(-2, 2),
            "f4": random.uniform(-2, 2), "f5": random.uniform(-2, 2),
            "f6": random.uniform(-2, 2), "f7": random.uniform(-2, 2),
            "f8": random.uniform(-2, 2), "f9": random.uniform(-2, 2),
        }
        self.client.post("/predict", json=payload)