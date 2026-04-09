from pathlib import Path
import os

#criando um caminho usando o os.path
caminho_arquivo = Path("pasta", "subpasta", "arquivo.txt")
print(caminho_arquivo)

#criando um caminho usando o pathlib
caminho_pathlib = Path("pasta") / "subpasta" / "arquivo.txt"
print(caminho_pathlib)

#onde o programa está sendo executado
print("Diretorio local:", os.getcw())

#criar uma nova pasta
Path("nova_pasta").mkdir(exist_ok=True)
print("criada ou já existia")


