# Mensagem de inicio com boas-vindas e nome e sobrenome
print('-' * 5, 'Bem-vindo a Loja de Marmitas do Cauã Araujo de Andrade', '-' * 5 )

# Apresentando o cardápio para os clientes, e adicionando símbolos para deixar a interface mais completa
print('-' * 5, 'Abaixo está registrado o Cardápio, sinta-se a vontade', '-' * 6)
print('-' * 66)
print('-' * 5, '|', 'Tamanho','|','Bife Acebolado(BA)','|','Filé de Frango(FF)','|','-' * 5)
print('-' * 5, '|', ' '* 2,'P', ' '* 2, '|',' ' * 4,'R$ 16.00',' '* 5,'|', ' ' * 4,'R$ 15.00',' '* 4,'|', '-' * 5)
print('-' * 5, '|', ' '* 2,'M', ' '* 2, '|',' ' * 4,'R$ 18.00',' '* 5,'|', ' ' * 4,'R$ 17.00',' '* 4,'|', '-' * 5)
print('-' * 5, '|', ' '* 2,'G', ' '* 2, '|',' ' * 4,'R$ 22.00',' '* 5,'|', ' ' * 4,'R$ 21.00',' '* 4,'|', '-' * 5)
print('-' * 66)

# Acumulador para somar o valor total de todos os pedidos
total = 0

# Loop principal, para repetir se for o desejo do cliente
while True:
    # Loop para conferir se o sabor escolhido pelo cliente é válido
    # obs.: com utilização de .upper(), para aceitar ate mesmo letras minúsculas
    while True:
       sabor = input('Digite o sabor desejado (BA/FF): ').upper()
       if sabor == 'BA' or sabor == 'FF':
           break
       else:
           print('Sabor inválido. Tente novamente.')

    # Loop para conferir se é válido o tamanho da marmita escolhida
    # obs.: com utilizção de .upper(), para aceitar ate mesmo letras minúsculas
    while True:
       tamanho = input('Digite o tamanho desejado (P/M/G): ').upper()
       if tamanho == 'P' or tamanho == 'M' or tamanho == 'G':
          break
       else:
          print('Tamanho inválido. Tente novamente.')

    # Adicionando o nome completo do sabor, para depois ser adicionado no print
    if sabor == 'BA':
       nome_sabor = 'Bife Acebolado'
    else:
        nome_sabor = 'Filé de Frango'

    # Utlizando condicionais aninhadas para definir o preço do sabor e tamanho ecolhido pelo cliente
    if sabor == 'BA':
       if tamanho == 'P':
         preco = 16
       elif tamanho == 'M':
         preco = 18
       else:
         preco = 22
    elif sabor == 'FF':
       if tamanho == 'P':
         preco = 15
       elif tamanho == 'M':
         preco = 17
       else:
         preco = 21

    # soma o preço do pedido atual ao total acumulado
    total += preco

    # Exibe ao cliente o valor do seu pedido feito e o total até o momento
    print(f'Você pediu uma marmita: {nome_sabor}, e tamanho: {tamanho}, saindo por R$ {preco:.2f}')
    print(f'Valor total do pedido: R$ {total:.2f}')

    # Pergunta se o cliente deseja continuar fazendo pedidos, se sim ele faz outro pedido, se não o pedido encerra
    continuar = input('Deseja pedir mais alguma coisa? [S/N]: ').upper()
    if continuar == 'S':
        continue
    else:
        break

# Apresenta o valor final a pagar e finalizando o pedido
print('-' * 50)
print(f'O valor total a pagar é de R$ {total:.2f}')
print('Pedido finalizado com sucesso!')



