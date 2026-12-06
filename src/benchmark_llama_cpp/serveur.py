import os
import subprocess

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


class Serveur_llm:
    llama_server: str
    server_pid: int

    def __init__(self):
        self.llama_server =  get_serveur_path()
        self.server_pid = 0

    def run_serve(self, cmd:list[str]):
        cmd.insert(0, self.llama_server)
        try:
            res = subprocess.run(cmd)
        except (subprocess.CalledProcessError, FileNotFoundError) as e:
            print(f"Execution error: {e}")