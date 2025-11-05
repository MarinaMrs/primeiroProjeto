num1=float(input("Escolha um numeral "))
num2=float(input("Escolha um numeral "))
operação=input ("Escolha a operação ")
match operação:
    case "+":
        soma = num1 + num2
        print (f"{num1} + {num2} = {soma}")
    case "-":
        subtração= num1-num2
        print (f"{num1} - {num2} = {subtração}")
    case "*":
        multiplicação= num1*num2
        print (f"{num1} * {num2} = {multiplicação}")
    case "/":
        divisão= num1/num2
        print (f"{num1} / {num2} = {divisão}")
    case _:
        print("Operação inválida")