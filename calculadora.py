def calculadora():
    def add_num(a, b):
        return f'Resultado: {a + b}'

    def sub_num(a, b):
        return f'Resultado: {a - b}'

    def mult_num(a, b):
        return f'Resultado: {a * b}'

    def div_num(a, b):
        if b == 0:
            return 'Impossível dividir por 0.'
        else:
            return f'Resultado: {a / b}'

    def verif_cont():
        # Verificação para sair ou continuar o programa
        while True:
            try:
                user_input = input('\nDeseja continuar?[S/N]: ')
                verif = user_input.upper()

            except ValueError:
                print('Por favor, use apenas S para sim, ou N para não.')
                continue

            if verif != 'S' and verif != 'N':
                print('Por favor, use apenas S para sim, ou N para não.')
                continue
            elif verif == 'N':
                print('\nObrigado por utilizar o programa! \nCriado por Luis Cirino.')
                break
            else:
                return calculadora()

    def menu():
        print('\n[1] Adição.')
        print('[2] Subtração.')
        print('[3] Multiplicação.')
        print('[4] Divisão.\n')
        print('[0] Sair.\n')

    # Verificação dos dois números inseridos
    while True:
        try:
            num_a = float(input('Escolha um número: '))
            num_b = float(input('Escolha outro número : '))
        except ValueError:
            print('Digite apenas valores numéricos de 1 a 4!\n')
            continue

        menu()
        # Verificação das escolhas do menu
        while True:
            try:
                sel_option = int(input('Qual opção deseja escolher?: '))
                assert 0 <= sel_option < 5

                if sel_option == 0:
                    break
                elif sel_option == 1:
                    print(add_num(num_a, num_b))
                elif sel_option == 2:
                    print(sub_num(num_a, num_b))
                elif sel_option == 3:
                    print(mult_num(num_a, num_b))
                elif sel_option == 4:
                    print(div_num(num_a, num_b))

                break
            except ValueError:
                print('Digite apenas valores numéricos de 1 a 4!\n')

            except AssertionError:
                print('Selecione opções de 1 a 4 apenas!\n')

        return verif_cont()

if __name__ == '__main__':
    calculadora()
