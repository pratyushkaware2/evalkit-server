from fastapi import FastAPI
from evalkit_server.schema import EvalRequest, EvalResponse
import asyncio
import tempfile
import os, time 

app = FastAPI()
sem = asyncio.Semaphore(10)  # Limit to 10 concurrent evaluation

@app.post("/eval")
async def run_eval(request: EvalRequest) -> EvalResponse:
    async with sem: 
        result, stdout, stderr, duration_ms = await run_sandbox(request)
        return EvalResponse(
            task_id=request.task_id,
            result=result,
            stderr=stderr,
            stdout=stdout,
            docker_image=request.docker_image,
            timeout_ms=request.timeout_ms,
            duration_ms=duration_ms
        ) 

async def run_sandbox(request: EvalRequest) -> tuple[str, str, str, int]:
    fd, path = tempfile.mkstemp(suffix=".py")
    try:
        os.write(fd, (request.rollout_code + "\n" + request.test_code).encode())  # Write the rollout code to the file
        os.close(fd)  # Close the file descriptor after writing
        st = time.time_ns()
        proc = await asyncio.create_subprocess_exec("docker", "run", "--rm", 
                                                    "-v", f"{path}:/code.py", 
                                                    "--network", "none",
                                                    "--memory", "256m",
                                                    "--cpus", "0.5",
                                                    request.docker_image, 
                                                    "python", "/code.py",
                                                    stdout=asyncio.subprocess.PIPE,
                                                    stderr=asyncio.subprocess.PIPE)
        try:
            b_stdout, b_stderr = await asyncio.wait_for(proc.communicate(), timeout=request.timeout_ms / 1000)
        except asyncio.TimeoutError:
            proc.kill()
            return "timeout", "", "", int((time.time_ns() - st) / 1000000)
        duration_ms = int((time.time_ns() - st) / 1000000) 
        stdout = b_stdout.decode()
        stderr = b_stderr.decode()
        if proc.returncode != 0 and "AssertionError" in b_stderr.decode().strip():
            result = "some_failed"
        elif proc.returncode != 0:
            result = "runtime_error"
        else:
            result = "all_passed"
    finally:
        os.unlink(path)
    
    return result, stdout, stderr, duration_ms