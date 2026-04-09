pergunta = input("Deseja ler arquivo(1) ou mandar um texto(2)? (Escolha entre 1 / 2):  ")
if pergunta == "1":
    arquivoTxt = input("Digite aqui o nome do arquivo que estiver nesse diretório ")
    with open(f"{arquivoTxt}", "r", encoding="utf-8") as arquivo:
        txt_inpt = arquivo.read()
        b = txt_inpt.count(" ")
        print(f"quantidade de palabras é {b + 1}")
elif pergunta == "2":
    txt_inpt = input('')
    b = txt_inpt.count(" ")
    print(f"quantidade de palabras é {b + 1}")
    print(txt_inpt.startswith(""))
    print(txt_inpt.endswith(""))     
    print(txt_inpt.isalpha())            # USAR F STRING
    print("apenas numeros?", txt_inpt.isdigit())            
    print(txt_inpt.isspace())            
    print("Tudo Minusculo?", txt_inpt.islower())            
    print("Tudo Maiusculo?", txt_inpt.isupper())

    #txt_inpt.find("mundo")        # Retorna índice ou -1
    #txt_inpt.index("mundo") 
else:
    print('Erro')

