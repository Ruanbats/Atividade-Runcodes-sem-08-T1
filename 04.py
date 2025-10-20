def me(n1, n2, n3, n4, n5):
    numeros = [n1, n2, n3, n4 ,n5]
    media = sum(numeros) / 5
    print(f"A média entre eles é igual a {media:.2f}")
    print("Números maiores que a média:")
    for num in numeros:
        if num > media:
            print (f"{num:.2f}")
            
def main():
    #Entrada de dados
    print("Digite cinco números inteiros, para descobrir a média entre eles e quais são maiores que a média.")
    print("Primeiro número:")
    n1 = int(input())
    print("Segundo número:")
    n2 = int(input())
    print("Terceiro número:")
    n3 = int(input())
    print("Quarto número:")
    n4 = int(input())
    print("Quinto número:")
    n5 = int(input())
    
    #Processamneto
    media = me(n1, n2, n3, n4, n5)
    
    #Saida de dados
    media

if __name__ == '__main__':
    main()
