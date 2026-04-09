#classe: molde: um "projeto" para criar projetos
#objeto: é uma copia criada a partir da classe, com dados e comportamentos
#atributo: informação que o objeto guarda
#Método: ação que o objeto pode fazer

#definindo uma classe:
class Pessoa:
    #metodo chamado para criar obj
    def __init__(self, nome, idade):
        self.nome = nome #atributo nome
        self.idade = idade #atributo idade
    
    def apresentar(self):
        print()
#cirando objs
p1 = Pessoa("Maria", 30)
p2 = Pessoa("joao", 31)

p1.apresentar()
p2.apresentar()