# 2UP - Barbearia "Calvo Cabelos"

#Criando uma lista de Clientes para fins de testes.
client_1 = {
    'name' : 'Jonny',
    'service' : ['Corte Tesoura', 'Barba'],
    'value' : [25, 15]
}

client_2 = {
    'name' : 'Marc',
    'service' : ['Corte Máquina'],
    'value' : [20]
}

client_3 = {
    'name' : 'Cole',
    'service' : ['Corte esoura e Máquina', 'Barba'],
    'value' : [28, 15]
}

clients = [client_1, client_2, client_3]

hair = 0
beard = 0
biling = 0
customers = 0

#Início do loop do programa.

while True:
    
    #Menu apresentando as funcionalidades e serviços da barbearia.
    print('\n====== Barbearia ======')
    print('\n=== Serviços ===')
    print('--> Corte Tesoura R$25')
    print('--> Corte Máquina R$20')
    print('--> Corte Máquina e Tesoura R$28')
    print('--> Barba R$15')

    print('\n(1) - Adicionar novo cliente.')
    print('(2) - Atender cliente.')
    print('(3) - Mostrar fila.')
    print('(4) - Exibir relatório do dia.')
    print('(0) - Sair.')
    option = int(input('>'))
    
    #Adiciona um cliente sempre ao fim da lista, com o nome e acrescentando serviços por meio de um outro loop interno finalizado ao fim das inserções.
    if option == 1:
        print('\nAdicionar novo cliente.')

        print('Insira o nome:')
        newName = input('>')
        services = []
        values = []
        
        while True:
            print('\nInsira um serviço:')
            print('(Digite apenas a sigla em parentêses)')

            print('\n=== Serviços ===')
            print('--> Corte Tesoura (ct) R$25')
            print('--> Corte Máquina (cm) R$20')
            print('--> Corte Máquina e Tesoura (cmt) R$28')
            print('--> Barba (b) R$15')
            newService = input('>')

            if newService == 'ct':
                service = 'Corte Tesoura'
                newValue = 25
            elif newService == 'cm':
                service = 'Corte Máquina'
                newValue = 20
            elif newService == 'cmt':
                service = 'Corte Máquina e Tesoura'
                newValue = 28
            elif newService == 'b':
                service = 'Barba'
                newValue = 15
            
            services.append(service)
            values.append(newValue)
            
            print('Deseja inserir mais algum serviço? (Y/n)')
            option2 = input('>')
            
            if option2 == 'n':
                
                break
            
        newClient = {
            'name' : newName,
            'service' : services,
            'value' : values
        }

        clients.append(newClient)
    
    #'Atende' o primeiro cliente na lista, insere os dados nos contadores e remove da lista.
    elif option == 2:
       
       if len(clients) > 0:
        payment = 0

        print('\nIniciando atendimentos.')

        print('Nome: ' + str(clients[0]['name']))

        print('--> Atendimento:')
        
        for i in range(0, len(clients[0]['value'])):
                payment = payment + clients[0]['value'][i]

        for i in range(0, len(clients[0]['service'])):
                print('- ' + clients[0]['service'][i] + '.')

                if 'Corte' in clients[0]['service'][i]:
                    hair = hair + 1

                elif 'Barba' in clients[0]['service'][i]:
                    beard = beard + 1

        print('\nPagamento: R$' + str(payment))
        customers = customers + 1 
        biling = biling + payment         
        clients.pop(0)

       else:
           print('\nSem clientes...')
       
    #Mostra a fila de clientes.
    elif option == 3:
        print('\nMostrar fila de clientes.')

        for client in clients:
            print('Nome: ' + str(client['name']))

            for i in range(0, len(client['service'])):
                print('--> R$' + str(client['value'][i]) + ' ' + str(client['service'][i]))

    #Exibe um relatório de faturamento.
    elif option == 4:

        print('=== Relatório ===')
        print('--> Cortes: ' + str(hair))
        print('--> Barbas: ' + str(beard))
        print('--> Clientes: ' + str(customers))
        print('--> Faturamento: R$' + str(biling))

    elif option == 0:
        
        break