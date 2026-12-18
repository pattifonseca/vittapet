from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, nome:str,idade:int,peso:float, tutor:str):
        self.nome = nome
        self.idade = idade
        self.peso = peso
        self.tutor = tutor


    @abstractmethod
    def verificar_porte(self):
        pass

    def exibir_dados(self):
        return (
            f"Animal:{self.nome}"
            f"\nTutor: {self.tutor}"
            f"\nIdade: {self.idade}"
            f"\nPeso: {self.peso:.3f} kg"
            
        )

class Cachorro(Animal):
    def __init__(self, nome:str, idade:int, peso:float, raca:str, tutor:str):
        super().__init__(nome, idade, peso, tutor)
        self.raca = raca

    def verificar_porte(self):
        if self.peso <= 10:
            return "Porte pequeno"

        elif self.peso <= 25:
            return "Porte médio"

        else:
            return "Porte grande"
        
       
    def exibir_dados(self):
        dados = super().exibir_dados()
        return f"{dados}\nRaça: {self.raca}"
        

class Gato(Animal):
    def __init__(self, nome:str, idade:int, peso:float, cor:str, tutor:str):
        super().__init__(nome, idade, peso, tutor)
        self.cor = cor

    def verificar_porte(self):
        if self.peso <= 3:
            return "Porte pequeno"

        elif self.peso <= 6:
            return "Porte médio"

        else:
            return "Porte grande"
        
    def exibir_dados(self):
        dados = super().exibir_dados()
        return f"{dados}\nCor: {self.cor}"
        

class Ave(Animal):
    def __init__(self, nome:str, idade:int, peso:float, especie:str, tutor:str):
        super().__init__(nome, idade, peso, tutor)
        self.especie = especie

    def verificar_porte(self):
        if self.especie in ["Canário", "Calopsita", "Perequito"]:
            return "Porte pequeno"

        elif self.especie in ["Papagaio", "Arara"]:
            return "Porte grande"

        else:
            return "Espécie não classificada"
        

    def exibir_dados(self):
        dados = super().exibir_dados()
        return f"{dados}\nEspecie: {self.especie}"
       


def cadastrar_animais(animais):
 
    while True:
        try:
            print()
            tipo_animal = int(input("Escolha o animal:"
                                    "\n1 - Cachorro"
                                    "\n2 - Gato"
                                    "\n3 - Ave"
                                    "\nOpção: "))
            if tipo_animal not in (1, 2, 3):
                print("Opção inválida!")
                continue
            print()

            tutor = str(input("Nome do tutor: ")).strip().title()
            if not tutor or not tutor.replace(" ", "").isalpha():
                print("Dados inválidos. Preencha os campos corretamente!")
                continue  

            nome = str(input("Nome do animal: ")).strip().title()
            if not nome or not nome.replace(" ", "").isalpha():
                print("Dados inválidos. Preencha os campos corretamente!")
                continue
        
            idade = int(input("Idade: "))
            if idade <=0: 
                print("Dados inválidos!A idade não pode ser negativo")
                continue

            peso = float(input("Peso: ").replace(",","."))
            if peso <=0 :
                print("Dados inválidos!O peso não pode ser negativo")
                continue
                
            if tipo_animal == 1: 
                raca = input("Raça: ").strip()
                if not raca or not raca .replace(" ","").isalpha():
                    print("Dados inválidos. Preencha os campos corretamente!")
                    continue
                animal_cadastrado = Cachorro(nome, idade, peso, raca, tutor)
                
        
            elif tipo_animal == 2:
                cor = input("Cor: ").title()
                if not cor or not cor.replace(" ", "").isalpha():
                    print("Dados inválidos. Preencha os campos corretamente!")
                    continue
                animal_cadastrado = Gato(nome, idade, peso, cor, tutor)
                
              
            else:
                especie = input("Espécie: ").title()
                if not especie or not especie.replace(" ","").isalpha():
                    print("Dados inválidos. Preencha os campos corretamente!")
                    continue
                animal_cadastrado = Ave(nome, idade, peso, especie, tutor)
                
   
    
            animais.append(animal_cadastrado)
            print("Cadastro concluído com sucesso!")
            print()
            return animal_cadastrado
        
        except ValueError:
            print("Dados preenchidos incorretamnete")
            
      


