import os

class ServeurDoesntExiste(Exception):
    def __init__(self, msg: str = "llama-server binary doesnt exist"):
        super().__init__(msg)

class ServeurNotExecutable(Exception):
    def __init__(self, msg: str = "llama-server binary is not executable"):
        super().__init__(msg)


def get_serveur_path() -> str | None:
    try:
        llama_server: str = os.environ['LLAMA_SERVER']
        if os.path.exists(llama_server) is False:
            raise ServeurDoesntExiste
        if os.access(llama_server, os.X_OK) is False:
            raise ServeurNotExecutable
    except KeyError as e:
        print(f"os.environ.KeyError: {e}")
        exit(1)
    except (ServeurDoesntExiste, ServeurNotExecutable) as e:
        print(e)
        exit(1)
    return llama_server