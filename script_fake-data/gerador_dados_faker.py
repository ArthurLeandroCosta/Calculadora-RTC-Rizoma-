from faker import Faker
import pandas as pd

# Motivo de escolher apenas português é que a calculadora nova de dados tributario é do brasil então não faz sentido gerar dados de outros países.
faker = Faker(locale='pt-br')  

print(faker.name())
print(faker.cnpj())
print(faker.cpf())
print(faker.address())
print(faker.city())
print()


nome = []
cnpj = []
cpf = []
endereco = []
cidade = []
empresa = []
for i in range (0,100):
    nome.append(faker.name()),
    cnpj.append(faker.cnpj()), 
    cpf.append(faker.cpf()),
    endereco.append(faker.address()),
    cidade.append(faker.city()),
    empresa.append(faker.company())
   
print(empresa) 
    



