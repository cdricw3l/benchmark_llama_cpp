from ..interface import Benchmark ,Static_param, get_static_params, get_benchmark
from .serveur import  get_serveur_path


if __name__ == "__main__":
    
    llama_server: str = get_serveur_path()
    static_param: Static_param | None = get_static_params()
    benchmark: list[Benchmark] = get_benchmark()
    print(benchmark)
    # b : Benchmark = Benchmark(**benchmark)
    # cmd : str = build_commande(b, static_param)
    # print(cmd)
