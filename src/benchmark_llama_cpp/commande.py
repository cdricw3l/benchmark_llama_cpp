from benchmark_llama_cpp.interface import Benchmark , Static_param

def get_flags(key: str) -> str:
    return "".join(['--',key])

def build_commande(benchmark: Benchmark, static_params: Static_param) -> list[str]:
    cmd: list[str] = []

    for arg in benchmark.args:
        cmd.append(arg)
        cmd.append(benchmark.args.get(arg))
    for arg in static_params:
        if arg[0] == 'mmproj' and get_flags('mmproj') in benchmark.optional_args:
            cmd.append(get_flags(arg[0]))
            cmd.append(arg[1])
        elif arg[0] == 'md' and get_flags('md') in benchmark.optional_args:
            ar = "".join(['-', arg[0]])
            cmd.append(ar)
            cmd.append(arg[1])
        else:
            if arg[0] == 'n' or arg[0] == 'md':
                ar = "".join(['-', arg[0]])
            else:
                ar = get_flags(arg[0])
            cmd.append(ar)
            cmd.append(arg[1])
    return cmd
