'''Faça uma função dia_de_semana(numero) que recebe um número de 1 a 7 e retorna o nome do dia da semana correspondente, sendo 1 para "Segunda-Feira", 2 para "Terça-Feira", 
3 para "Quarta-Feira", 4 para "Quinta-Feira", 5 para "Sexta-Feira", 6 para "Sábado" e 7 para "Domingo"'''

def dia_de_semana(numero):
    match numero:
        case 1:
            return "Segunda-Feira"
        case 2:
            return "Terça-Feira"
        case 3:
            return "Quarta-Feira"
        case 4:
            return "Quinta-Feira"
        case 5:
            return "Sexta-Feira"
        case 6:
            return "Sábado"
        case 7:
            return "Domingo"
        case _:
            return "Dia Inválido!"
        

#Fora da função!
entrada = int(input("Digite um número de 1 a 7 para o dia da semana: "))

#chamar a função com o valor da entrada
resultado = dia_de_semana(entrada)
print(resultado)