'''Crie uma função estado_luz(status) que recebe uma string com o estado de luz: "ligado, "desligado", "piscando".
Use match-case para retornar as seguintes mensagens:
"Luz ligada" para "on"
"Luz apagada" para "off"
"Luz piscando" para "blink"
Ae for qualquer outro valor, "Estado desconhecido"'''

def estado_luz(status):
    match status:
        case "Luz ligada":
            return "On"
        
        case "Luz apagada":
            return "Off"
        
        case "Luz piscando":
            return "Blink"
        
        case _:
            return "Estado Inválido"
        
print(estado_luz("Luz piscando"))