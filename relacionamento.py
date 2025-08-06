class Pessoa: 
    def __init__(self,nome): #init -> inicializar um objeto
        self.nome = nome
        self.parceiros = []

    def adicionar_parceiro(self,relacionamento):
        self.parceiros.append(relacionamento)

    def mostrar_parceiros(self):
        if not self.parceiros:
            print(f"{self.nome} não possui parceiros registrados. ")
        else:
            print(f"Parceiros amorosos de {self.nome}")
            for rel in self.parceiros:
                if rel.pessoa1 == self:
                    parceiro = rel.pessoa2
                else:
                    parceiro = rel.pessoa1
                print(f" - {parceiro.nome}, desde {rel.ano_inicio}")


class Relacionamento:
    def __init__(self, pessoa1, pessoa2, ano_inicio): #self: relacionado ao objeto que está sendo criado/manipulado
        self.pessoa1 = pessoa1
        self.pessoa2 = pessoa2
        self.ano_inicio = ano_inicio 

    def mostrar_informacao(self):
        print(f"{self.pessoa1.nome} e {self.pessoa2.nome} estão juntos desde {self.ano_inicio}")


#Criando pessoas
Juliette = Pessoa ("Juliette")
Davi_Britto = Pessoa ("Davi Britto")
Juh_Mazzoco = Pessoa ("Juh Mazzoco")
Ghard = Pessoa ("G.hard")
Lucas_penteado = Pessoa ("Lucas penteado")
Karol_Conka = Pessoa ("Karol Conká")
Belly = Pessoa ("Belly")
Conrad = Pessoa ("Conrad")

#Criando relacionamento
Relacionamento1 = Relacionamento (Juliette,Davi_Britto, 2015)
Relacionamento2 = Relacionamento (Juh_Mazzoco,Ghard, 2025)
Relacionamento3 = Relacionamento (Lucas_penteado,Karol_Conka, 2021)
Relacionamento4 = Relacionamento (Belly,Conrad, 2022)
Relacionamento5 = Relacionamento (Karol_Conka,Juliette, 2024)

#Associar relacionemantos

Juliette.adicionar_parceiro(Relacionamento1)
Davi_Britto.adicionar_parceiro(Relacionamento1)

Juh_Mazzoco.adicionar_parceiro(Relacionamento2)
Ghard.adicionar_parceiro(Relacionamento2)

Lucas_penteado.adicionar_parceiro(Relacionamento3)
Karol_Conka.adicionar_parceiro(Relacionamento3)

Belly.adicionar_parceiro(Relacionamento4)
Conrad.adicionar_parceiro(Relacionamento4)

Karol_Conka.adicionar_parceiro(Relacionamento5)
Juliette.adicionar_parceiro(Relacionamento5)

#Exibir
#Ana.mostrar_parceiros()
Juliette.mostrar_parceiros()