nome = (input("Digite seu nome:")).upper()    #lower() no caso de minúsculo
salario = float(input("Digite seu salário bruto: ").replace(',','.'))
#INSS
if(salario >=3000):
    inss=(salario*0.11)
elif(salario>=2000):
    inss=(salario*0.09)
else:
    inss = salario*0.08
#Vale_transporte
if (salario>=2000):
    vale=salario*0.06
else:
    vale=salario*0.05
#bonus
if (salario>=3000):
    bonus=300
else:
    bonus=200
#Cargo
if(salario >=3000):
    cargo="Acionista"
elif(salario>=2000):
    cargo="Gerente"
else:
    inss = salario*0.08
    cargo="Vendedor"

salarioLiquido=salario-(inss+vale)+bonus
#Saídas
print(f"Nome: {nome}")
print(f"Salário: R$ {salario:.2f}".replace('.',','))
print(f"INSS: {inss:.2f}".replace('.',','))
print(f"Vale transporte: {vale:.2f}".replace('.',','))
print(f"Bônus: {bonus:.2f}".replace('.',','))
print(f"Cargo: {cargo}")
print(f"Salário Liquido: R$ {salarioLiquido:.2f}".replace('.',','))

'''
print ("Acionista",salario>=3000)
print ("Gerente",salario>=2000)
print ("Vendedor", salario<2000)

print(f"Nome: {nome} - {cargo}")
'''