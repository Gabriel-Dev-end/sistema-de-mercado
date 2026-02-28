def menu():
    print("--- MENU DE OPÇÕES ---")
    print("1.Adicionar Produto")
    print("2.Listar Valores")
    print("3.Remover Produto")
    print("4.Sair do programa")
    lista = []
    while True:
        op = int(input("\nSelecione uma opção de (1-4): "))
    
        match op:
            case 1:
                produto = input('Digite o nome do produto:')
                valor = float(input('Digite o valor do produto:'))
                lista.append([produto,valor])
                print(f"{produto}, Adiionado com sucesso")
            case 2:
                print("\n--- Itens na Lista ---")
                for index, item in enumerate(lista):
                    print(f"Index: {index} | Produto: {item[0]} | Valor: R$ {item[1]:.2f}")
            case 3:
                remover = int(input("Digite o Index do produto a ser removido: "))
                if 0 <= remover < len(lista):
                    lista.pop(remover)
                else:
                    print("Index inválido!")

menu()