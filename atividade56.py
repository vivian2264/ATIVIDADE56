# Receba uma frase e mostre:
# Quantas letras possui (ignorando espaços).
# Quantas vezes a letra “a” aparece (maiúscula ou minúscula).
# Em que posição ocorre a primeira e a última letra “a”.
# Recebe a frase do usuário
# Recebe a frase do usuário
frase = input("Digite uma frase: ")
num_letras = len(frase.replace(" ", ""))
qtd_a = frase.lower().count('a')
frase_lower = frase.lower()
pos_primeiro_a = frase_lower.find('a') + 1  
pos_ultimo_a = frase_lower.rfind('a') + 1   
print(f"Número de letras (sem espaços): {num_letras}")
print(f"Quantidade de vezes que a letra 'a' aparece: {qtd_a}")
if qtd_a > 0:
    print(f"Posição da primeira ocorrência de 'a': {pos_primeiro_a}")
    print(f"Posição da última ocorrência de 'a': {pos_ultimo_a}")
else:
    print("A letra 'a' não aparece na frase.")

