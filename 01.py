def aniv(d1, m1, a1, d2, m2, a2):
    idade = a1 - a2
    if(m1 < m2) or (m1 == m2 and d1 < d2):
                    idade -= 1
    return idade

def main():
    #Entrada de dados
    print("Digite a data atual e a data do seu nascimento para descobirir sua idade exata em anos.")
    print("Data atual:")
    print("Dia:")
    d1 = int(input())
    print("Mês:")
    m1 = int(input())
    print("Ano:")
    a1 = int(input())
    print("Data do seu nascimento:")
    print("Dia:")
    d2 = int(input())
    print("Mês:")
    m2 = int(input())
    print("Ano:")
    a2 = int(input())

    #Processamneto
    ida = aniv(d1, m1, a1, d2, m2, a2)

    #Saida de dados
    print(f"Sua idade é de {ida} anos.")

if __name__ == '__main__':
    main()
