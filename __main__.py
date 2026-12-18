from animais import *
from veterinarios import *
from consultas import *
from database import criar_tabelas, salvar_animal, salvar_veterinario, salvar_consulta

def menu():
    animais = []
    veterinarios =[]
    consultas = []


    while True:
        print( "="* 10,"VITTAPET",10*"=",
              "\n","="*3,"Cliníca Veterinaria",3*"=")
        print("1 - Cadastrar animais"
            "\n2 - Cadastrar veterinários"
            "\n3 - Agendamento de consulta"
            "\n4 - Listar consultas"
            "\n5 - sair")
        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
                     print("Opção não existetente. Tente novamente!")
            
        if opcao == 1:
            animal = cadastrar_animais(animais)
            if animal:
                salvar_animal(animal)
                print(animal.exibir_dados())
                print("Porte:", animal.verificar_porte())
                print()

        elif opcao == 2:
            veterinario = cadastrar_veterinario(veterinarios)
            if veterinario:
                salvar_veterinario(veterinario)
                print(veterinario.exibir_dados())
                print()

        elif opcao == 3:
            consulta = agendamento_consulta(animais,consultas,veterinarios)
            if consulta:
                salvar_consulta(consulta)
                print(consulta.exibir_dados())
                print()
                print(consulta.veterinario.realizar_atendimento(consultas))

        elif opcao == 4:
            if not consultas:
                print("Não existem consultas cadastradas!")

            else:
                exibir_consultas(consultas)
                
        elif opcao == 5:
            print("Encerrando o VittaPet. Até logo!")
            break
            
        else:
            print("Opção inexistente! Tente novamente.")

       
    
if __name__ == "__main__":
    criar_tabelas()
    print("Banco de dados preparado com sucesso")
    menu()

