from pydantic import BaseModel, ValidationError, Field
from .static_params import Static_param
import json

class Benchmark(BaseModel):
    id: str
    series: str
    series_name: str
    name: str
    args: dict[str, str]
    optional_args: list[str]

def get_benchmark() -> list[Benchmark]:
    try:
        with open("input/benchmark_llama_server_W7900_Qwen4_200_tokens_sans_thinking_typed.json", 'r') as f:
            bench: list[Benchmark] = json.load(f)
    except Exception as e:
        print(e)
        exit(1)
    return bench