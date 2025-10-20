def m_mn(n1):
    maior = n1
    menor = n1
    print("Segundo número:")
    n2 = int(input())
    if n2 > maior:
        maior = n2
    elif n2 < menor:
        menor = n2
    print("Terceiro número:")
    n3 = int(input())
    if n3 > maior:
        maior = n3
    elif n3 < menor:
        menor = n3
    print("Quarto número:")
    n4 = int(input())
    if n4 > maior:
        maior = n4
    elif n4 < menor:
        menor = n4
    print("Quinto número:")
    n5 = int(input())
    if n5 > maior:
        maior = n5
    elif n5 < menor:
        menor = n5
    return f"O maior número é o {maior}\nO menor número é o {menor}" 
    
def main():
    #Entrada de dados
    print("Digite cinco números inteiros, para descobirir o maior e o menor deles")
    print("Primeiro número:")
    n1 = int(input())
    
    #Processamneto
    m_m = m_mn(n1)

    #Saida de dados
    print(m_m)

if __name__ == '__main__':
    main()
