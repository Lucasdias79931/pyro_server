import Pyro5.api
from processing import ServerProcessing  # importe sua classe

def main():
    # Registrar o servidor no NameServer
    daemon = Pyro5.api.Daemon()  # cria o daemon do Pyro
    ns = Pyro5.api.locate_ns()   # localiza o Name Server
    uri = daemon.register(ServerProcessing)  # registra a classe
    ns.register("node.processing", uri)      # registra com um nome no Name Server

    print("Servidor Pyro5 rodando...")
    print("URI:", uri)
    daemon.requestLoop()  # loop de espera por chamadas

if __name__ == "__main__":
    main()
