from benchmark_llama_cpp.interface import Benchmark , Static_param, get_static_params, get_benchmark
from benchmark_llama_cpp.serveur import  get_serveur_path
from benchmark_llama_cpp.commande import build_commande
import time
import threading

def tread_test(value):
    
    i : int = 0
    while i < 10:
        print(f" Value = {value}")
        print(f"Incrementation. New value -> {value}")
        value += 1
        i += 1
        time.sleep(1)

def benchmark(llama_server_path: str, static_param: Static_param, benchmarks: list[Benchmark]):
    for benchmark in benchmarks:
        test = Benchmark.model_validate(benchmark)
        cmd = build_commande(test, static_param)
        print(cmd)

def main() -> None:
    # llama_server: str = get_serveur_path()
    # static_params: Static_param | None = get_static_params()
    # benchmarks: list[Benchmark] = get_benchmark()
    # benchmark(llama_server, static_params, benchmarks)

    value : list[int] = [0,0,0,0,0]
    threads: threading.Thread = []
    for i in enumerate(range(0,5)):
        t = threading.Thread(target= tread_test, args=(value[i[0]],))
        threads.append(t)
    if len(threads) > 0:
        print("Thread initialisation ok")

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()     

    
if __name__ == "__main__":
    main()