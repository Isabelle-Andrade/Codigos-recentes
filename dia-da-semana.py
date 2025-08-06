def dia_da_semana(dia):
    match dia:
        case "sábado" | "domingo":
             return "Fim de semana!"
        case "segunda" | "terça" | "quarta" | "quinta" | "sexta":
             return "Dia útil!"
        case _:
            return "Dia Inválido!" 

print(dia_da_semana("terça"))
print(dia_da_semana("joão"))
print(dia_da_semana("quinta"))