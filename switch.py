'''Exemplo de match case'''

def switch_case(valor):
    match valor:
        case 1:
            return "Um"
        case 2:
            return "Dois"
        case _:
            return "Desconhecido"