from locust import HttpUser, task

class EvalUserLoad(HttpUser):
    @task
    def eval_task(self):
        self.client.post("/eval", json={
            "task_id": "test_task",
            "rollout_code": "def add(a, b):\n    return a + b",
            "test_code": "assert add(1, 2) == 3",
            "docker_image": "python:3.11-slim",
            "timeout_ms": 5000
        })