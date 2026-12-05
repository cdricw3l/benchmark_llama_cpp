from interface import Benchmark , Static_param, ValidationError, get_static_params, get_benchmark

def get_flags(key: str) -> str:
    return "".join(['--',key])

def build_commande(benchmark: Benchmark, static_params: Static_param) -> str:
    cmd: list[str] = []
    for arg in benchmark.args:
        cmd.append(arg)
        cmd.append(benchmark.args.get(arg))
    for arg in static_params:
        if arg[0] == static_params.mmproj and get_flags(static_params.mmproj) in benchmark:
            cmd.append(get_flags(arg[0]))
            cmd.append(arg[1])
        elif arg[0] == static_params.md and get_flags(static_params.md) in benchmark:
            cmd.append(get_flags(arg[0]))
            cmd.append(get_flags(arg[1]))
        else:
            cmd.append(get_flags(arg[0]))
            cmd.append(arg[1])
    return " ".join(cmd)
