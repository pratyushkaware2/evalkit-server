# Evaluation Server for Rollout Solutions: (GSM8K, HUMANEVAL, MBPP)

This is a server for evaluating basic math and python solutions using fixed docker image of python 3.11. It's built to be scalable for simple problems. Can be used for reward labelling on sampled responses from an LLM.

## Locust metrics on gcloud c3-standard-22 (22 vCPUs, 88 GB Memory).
- `locust --headless -u 20 -r 5 --run-time 30s --host http://localhost:8000`
```
-------------------
| Metric |  Value |
-------------------
| req/s  | 10.57  |
| Min    | 255ms  |
| Median | 2000ms |
| p95    | 2400ms |
| Fails  | 0%     |
-------------------
```

## Usage:
```
uv sync
uv run uvicorn evalkit_server.app:app
```

## Notes:
- Docker in Docker support required if using docker file to run the server. (You can pass the docker socker into the container `-v /var/run/docker.sock:/var/run/docker.sock`)
- The memory and cpu limit is set very low as the datasets used don't require much compute.