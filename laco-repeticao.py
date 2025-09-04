# Lista com os dias da semana
dias_da_semana = ['segunda-feira', 'terça-feira', 'quarta-feira', 'quinta-feira', 'sexta-feira']

# Loop para contar os dias até o fim de semana
for dia in dias_da_semana:
    print(f"Aguardando o fim de semana... Hoje é {dia}!")

print("\nFinalmente! Chegou o Fim de Semana! 🎉🎉🎉")



# Lista de preços dos itens
precos = [10.50, 5.75, 20.00, 3.30, 7.99]

# Inicializando a variável para armazenar o total
total = 0

# Loop para somar o preço de cada item
for preco in precos:
    total += preco

# Exibindo o total
print("O preço total da compra é: R$", total)


# Lista simulando mensagens novas (True significa que há uma nova mensagem)
mensagens_novas = [True, True, False, True, False]  # Exemplo de mensagens
indice = 0  # Índice para controlar a posição da lista

# Loop enquanto houver mensagens novas
while indice < len(mensagens_novas) and mensagens_novas[indice]:
    print(f"Lendo a mensagem {indice + 1}...")
    # Resposta simulada
    print("Respondendo a mensagem...")
    
    # Após responder, marcar a mensagem como lida
    mensagens_novas[indice] = False
    
    # Passa para a próxima mensagem
    indice += 1

# Quando não houver mais mensagens novas
if indice < len(mensagens_novas):
    print("Não há mais mensagens novas.")


# Definindo os valores
valor_desejado = 100  # Valor a ser alcançado
economia_por_semana = 10  # Quantia economizada por semana
total_acumulado = 0  # Valor inicial acumulado
semanas = 0  # Contador de semanas

# Loop para acumular o valor
while total_acumulado < valor_desejado:
    total_acumulado += economia_por_semana  # Acumula o valor
    semanas += 1  # Conta uma nova semana

# Exibe o resultado
print(f"Você precisará de {semanas} semanas para economizar R$ {valor_desejado}.")


# Lista de alunos presentes
lista_de_presenca = ["Maria", "João", "Pedro", "Ana", "Lucas"]

# Nome do aluno que queremos verificar
aluno_procurado = "Pedro"

# Variável para indicar se o aluno foi encontrado
encontrado = False

# Loop para verificar se o aluno está na lista
for aluno in lista_de_presenca:
    if aluno == aluno_procurado:
        encontrado = True
        break  # Para o loop assim que encontrar o aluno

# Exibe o resultado
if encontrado:
    print(f"{aluno_procurado} está na lista de presença!")
else:
    print(f"{aluno_procurado} não está na lista de presença.")
