from datetime import datetime

class Consulta():
    def __init__(self,animais,veterinarios,data,horario,descricao):
        self.animal = animais
        self.veterinario = veterinarios
        self.data = data
        self.horario = horario
        self.descricao = descricao


    def registrar_consulta(self):
        print("Consulta registrada com sucesso!")

    def exibir_dados(self):
        return (f"Animal: {self.animal.nome}"
                f"\nVeterinário: {self.veterinario.nome}"
                f"\nData: {self.data}"
                f"\nDescrição: {self.descricao}"
        )

def agendamento_consulta(animais, consultas, veterinarios):
        if not animais:
            print("Não existem animais cadastrados!")
            return

        if not veterinarios:
            print("Não existem veterinários cadastrados!")
            return
        
        while True:
            print()
            nome_veterinario = str(input("Veterinario: ")).strip().capitalize()  

            veterinario_encontrado = None

            for vet in veterinarios:
                if vet.nome == nome_veterinario:
                    veterinario_encontrado = vet
                    break
            if veterinario_encontrado is None:
                print("Veterinário não está cadastrado!")
                continue
                    
            try:
                data = datetime.strptime(
                    input("Data (dd/mm/aaaa): ").strip(),
                    "%d/%m/%Y"
                    ).date()
            except ValueError:
                print("Data inválida! Digite novamente.")
                continue

            try:
                horario = datetime.strptime(
                    input("Horário (HH:MM): ").strip(),
                    "%H:%M"
                    ).time()
            except ValueError:
                print("Horário inválido! Digite novamente.")
                continue

            disponivel = True

            for consulta in consultas:
                if(consulta.veterinario == veterinario_encontrado
                   and consulta.data == data
                   and consulta.horario == horario):

                    disponivel = False
                    break

            if not disponivel:
                print("Veterinário já possui consulta nesse horário!")
                continue
            
            
            nome_animal = str(input("Animal: ")).strip().capitalize() 

            animal_encontrado = None

            for pet in animais:
                if pet.nome == nome_animal:
                    animal_encontrado = pet
                    break

            if animal_encontrado is None:
                print("O animal não está cadastrado")
                continue

            descricao = str(input("Motivo da consulta: ")).strip()
            if not descricao:
                print("Informe o motivo da consulta!")
                continue
            
            agendamento = Consulta(animal_encontrado,veterinario_encontrado,data,horario,descricao)

            consultas.append(agendamento)
            print("Consulta registrada com sucesso!")
            print()
            return agendamento
    
def exibir_consultas(consultas):
    for consulta in consultas:
        print()
        print("=" * 30)
        print(consulta.exibir_dados())
        print("=" * 30)
     

                

    
    

    
        