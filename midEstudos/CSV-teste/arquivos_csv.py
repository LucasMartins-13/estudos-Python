import csv

with open("contatos.csv", "w", newline="", encoding="utf-8") as f:
    escritor = csv.writer(f) 
    escritor.writerow(["Nome", "Telefone", "Email"])  # Primeira linha: cabeçalho
    escritor.writerow(["Ana", "1199999-0000", "ana@email.com"])
    escritor.writerow(["Bruno", "2198888-1111", "bruno@email.com"])

with open("contatos.csv", "r") as f:
    leitor = csv.reader(f)
    for linha in leitor:
        print("linha do csv:", linha)