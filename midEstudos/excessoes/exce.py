try:
    numero = int(input("Digite um número inteiro: "))
    resultado = 10 / numero
    print(f"Resultado: {resultado}")
except ValueError:
    print("Erro: você deve digitar um número inteiro.")
except ZeroDivisionError:
    print("Erro: não é possível dividir por zero.")
finally:
    print("Execução finalizada (com ou sem erro).")