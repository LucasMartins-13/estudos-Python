from argparse import Namespace
opcao = input(
)

match opcao:
    case "1":
        print("opicao 1")
    case "2":
        print("opcao 2")
    case outro:
        print(f"a opçao ({outro}) nao existe")


constantes = Namespace(pi=3.14 , e=2.71, r2=1.41)

constante = float(input())
match constante:
    case constantes.pi:
        print("essa é a constante PI")
    case constantes.e:
        print("essa é a constante E")
    case constantes.r2:
        print("essa é a constante R2")
    case outro: 
        print(f"a constante {outro} nao é conhecida")
