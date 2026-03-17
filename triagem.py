import pandas as pd
import matplotlib.pyplot as plt

# Carregar os dados
df = pd.read_csv('pacientes.csv')

# Lógica de Triagem
df['Status_PA'] = 'Normal'
df.loc[(df['Sistolica'] >= 140) | (df['Diastolica'] >= 90), 'Status_PA'] = 'ALERTA'

# Contar quantos pacientes estão em cada categoria
contagem = df['Status_PA'].value_counts()

#  Criar o Gráfico
print("Gerando gráfico de triagem...")
contagem.plot(kind='bar', color=['green', 'red'])

# Customizar o gráfico (Títulos e Nomes)
plt.title('Distribuição de Triagem: Pressão Arterial')
plt.xlabel('Status do Paciente')
plt.ylabel('Quantidade de Pacientes')
plt.xticks(rotation=0) # Deixa o nome "Normal" e "Alerta" retinho

#Salvar o grafico
plt.savefig('grafico triagem.png')

# Exibir o gráfico
plt.show()
