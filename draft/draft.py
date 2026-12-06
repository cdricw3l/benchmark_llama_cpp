import os
import subprocess
import time
from benchmark_llama_cpp.interface.static_params import Static_param, get_static_params
from benchmark_llama_cpp.commande import  build_commande
from benchmark_llama_cpp.interface.benchmark import Benchmark, get_benchmark
from benchmark_llama_cpp.serveur import Serveur_llm
import requests


def run_serve(server: Serveur_llm, cmd: list[str]):

    f = os.fork()
    if f == 0:
        cpid = os.getpid()
        print("We are children")
        serveur.run_serve()
    else:
        os.wait()
        print("We are parent")
    # try:
    #     res = subprocess.run(cmd)
    # except (subprocess.CalledProcessError, FileNotFoundError) as e:
    #     print(f"Execution error: {e}")

if __name__ == "__main__":
    serveur : Serveur_llm = Serveur_llm()

    static_params: Static_param = get_static_params()
    benchmarks: list[Benchmark] = get_benchmark()
    bench : Benchmark = Benchmark.model_validate(benchmarks[0])
    cmd: list[str] = build_commande(bench, static_params)


    run_serve()
   
