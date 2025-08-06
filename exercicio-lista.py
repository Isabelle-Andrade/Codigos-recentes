'''Crie uma função chamada ordernar_lista que recebe uma lista de números e retorna a lista ordenada em crescente.'''

def ordenar_lista(lista):
    if not lista:
        return []
    
    #Ordenar a lista
    lista_ordenada = sorted(lista)
    #Lista_decrescente = sorted (lista, reverse = True)
   
    print(f"Lista ordenada: {lista_ordenada}")
    
lista1 = [10,2,5,9,1,0]
ordenar_lista(lista1)