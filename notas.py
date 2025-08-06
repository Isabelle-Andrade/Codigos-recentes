'''Escreva uma função chamada classificar_nota
que recebe uma nota e retorna "Aprovado",
"Reprovado" ou "Em Recuperação", com base na nota.'''

def classificar_nota(nota):
    if nota >= 70:
        return "Aprovado!"
    
    elif nota <= 50:
        return "Em recuperação!"
    
    else:
        return "Reprovado!"  
    
print(classificar_nota(69))