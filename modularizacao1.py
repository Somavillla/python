def mostrar_resultado(media):
    print(f"Média: {media:.2f}")

total_notas = 2
nota1 = float(input("Digite o valor da primeira nota: "))
nota2 = float(input("Digite o valor da segunda nota: "))

media = (nota1 + nota2) / total_notas
mostrar_resultado(media)