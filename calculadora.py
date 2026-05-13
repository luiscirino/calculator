def calculadora():
    # Funções da calculadora
    def add_num (a= 0, b= 0):
        return a+b

    def sub_num (a= 0, b= 0):
        return a-b

    def mult_num (a= 0, b= 0):
        return a*b

    def div_num (a= 0, b= 1):
        return a/b

    def menu_calculadora():
        while True:
            try:
                print('[1] Adição.')
                print('[2] Subtração.')
                print('[3] Multiplicação.')
                print('[4] Divisão.\n')
                print('[0] Sair.\n')

                sel_option = int(input('Qual opção deseja escolher?: '))
                assert sel_option >= 0 and sel_option < 5

                break

            except ValueError:
                print('Digite apenas valores numéricos de 1 a 4!\n')

            except AssertionError:
                print('Selecione opções de 1 a 4 apenas!\n')

            if sel_option == 0:
                break
            elif sel_option == 1:
                add_num()
            elif sel_option == 2:
                sub_num()
            elif sel_option == 3:
                mult_num()
            elif sel_option == 4:
                div_num()



if __name__ == '__main__':
    calculadora()
