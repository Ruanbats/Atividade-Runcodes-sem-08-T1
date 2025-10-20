def data(d1, m1, a1, d2, m2, a2):
    data1 = (a1, m1, d1)
    data2 = (a2, m2, d2)
    if data1 > data2:
        return f"{d1}/{m1}/{a1}"
    elif data2 > data1:
        return f"{d2}/{m2}/{a2}"
        
def main():
    #Entrada de dados
    print("Digite 2 datas, cada uma composta por dia, mês e ano e descubra qual delas é a mais recente")
    print("Primeira data:")
    print("Dia:")
    d1 = int(input())
    print("Mês:")
    m1 = int(input())
    print("Ano:")
    a1 = int(input())
    print("Segunda data:")
    print("Dia:")
    d2 = int(input())
    print("Mês:")
    m2 = int(input())
    print("Ano:")
    a2 = int(input())

    #Processamneto
    dt = data(d1, m1, a1, d2, m2, a2)

    #Saida de dados
    print(f"A data mais recente é {dt}.")

if __name__ == '__main__':
    main()
