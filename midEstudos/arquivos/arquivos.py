
#criando e escrevendo no arquivo
with open("exemplo.txt", "w") as f:
    f.write("primeira linha")

#lendo o conteudo 
with open("exemplo.txt", "r") as f:
    conteudo = f.read()
print(conteudo)

#adcionando conteudo
with open("exemplo.txt", "a") as f:
    f.write("\nSegunda Linha")

