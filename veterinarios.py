class Veterinario():
    def __init__(self,nome,crmv,especialidade):
        self.__nome = nome
        self.__crmv = crmv
        self.__especialidade = None
        self.especialidade = especialidade

    @property
    def nome(self):
        return self.__nome

    @property
    def crmv(self):
        return self.__crmv

    
    @property
    def especialidade(self):
        return self.__especialidade

    @especialidade.setter
    def especialidade(self,nova_especialidade) :
        if not nova_especialidade or not nova_especialidade.strip():
            raise ValueError("Os dados devem ser preenchidos corretamente!")
        self.__especialidade = nova_especialidade


    def exibir_dados(self):
        return (f"Nome :{self.__nome}"
               f"\nCRMV: {self.__crmv}"
               f"\nEspecialidade: {self.__especialidade}"
        )
    
    
    def realizar_atendimento(self,consultas):
        consultas_veterinario = []

        for consulta in consultas:
            if consulta.veterinario == self:
                consultas_veterinario.append(consulta)

        if consultas_veterinario :
            resultado = ""

            for consulta in consultas_veterinario:
                resultado += (
                    f"\nAnimal:{consulta.animal.nome}"
                    f"\nData: {consulta.data.strftime('%d/%m/%Y')}"
                    f"\nHorário: {consulta.horario.strftime('%H:%M')}"
                    f"\nMotivo: {consulta.descricao}\n"
                )
                
            return resultado
        else:
            return f"O vaterinátio {self.__nome} não possui consultas agendadas"
        
        
def cadastrar_veterinario(veterinarios):
    while True:
        print()
        nome = str(input("Nome do veterinário: ")).strip().title()

        if not nome or not nome.replace(" ","").isalpha():
            print("Dados inválidos. Preencha os dadods corretamente!")
            continue

        crmv  = str(input("CRMV: ")).strip().upper()

        if not crmv or not crmv.isalnum():
            print("CRMV inválido")
            continue

        crmv_duplicado = False

        for vet in veterinarios:
            if vet.crmv == crmv:
                print("CRMV já cadastrado!")
                crmv_duplicado = True
                break

        if crmv_duplicado:
            continue

        especialidade = str(input("Especialidade: ")).strip().title()

        if not especialidade or not especialidade.replace(" ", "").isalpha():
            print("Dados inválidos. Preencha os dados corretamente")
            continue
      
        veterinario = Veterinario(nome, crmv, especialidade)
        veterinarios.append(veterinario)
        print("Cadastro concluído com sucesso!")
        print()
        return veterinario
      

           
