def i_m_c(ma, a):
    imc = ma / (a ** 2)
    if imc < 18.5:
        imc_m = "Abaixo do peso"
    elif imc < 25:
        imc_m = "Peso normal"
    elif imc < 30:
        imc_m = "Sobrepeso"
    elif imc < 35:
        imc_m = "Obeso leve"
    elif imc < 40:
        imc_m = "Obeso moderado"
    else:
        imc_m = "Obeso mórbido"
    return f"Seu IMC é igual a {imc:.2f}\nSua classificação é: {imc_m}"
def main():
    #Entrada de dados
    print("Digite seu peso em Kg(quilogramas) e sua altura em M(metros), para descobirir seu IMC e sua classificação.")
    print("Peso:")
    massa = float(input().strip("Kg"))
    print("Altura:")
    altura = float(input().strip("M"))

    #Processamento
    IMC = i_m_c(massa, altura)
    
    #Saida de dados
    print(IMC)

if __name__ == '__main__':
    main()
