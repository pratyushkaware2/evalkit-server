from pydantic import BaseModel
from typing import Literal

class EvalRequest(BaseModel):
    task_id: str
    rollout_code: str
    test_code: str
    docker_image: str
    timeout_ms: int
    
class EvalResponse(BaseModel):
    task_id: str
    result: Literal["all_passed", "some_failed", "runtime_error", "timeout"] 
    stderr: str
    stdout: str
    docker_image: str
    timeout_ms: int
    duration_ms: int
    
    
    