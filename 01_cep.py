#  %%

#  importação das bibliotecas
import requests #  para realizar requisições na web
import json #  para tratar listas/dicionários para arquivos JSON
from tqdm import tqdm
import pandas as pd

#  %%

#  Pegamos vários CEPs
ceps = [
    "01519000",
    "13329120", 
    "21870370",
    "14400460",
    "21645522",
    "13600110",
    "21051090",
    "09656000",
    "53420160",
    "01311902",
    "19060100",
    "58038200",
    "02319000",
    "02319135"
    ]

#  endereço onde quer fazer a requisição
url = "https://viacep.com.br/ws/{cep}/json/"

#  criação da lista de CEPs
#  tqdm mostra o qt de CEPs já carregou pela barrinha
dados = []
for i in tqdm(ceps):
    resposta = requests.get(url.format(cep=i))
    if resposta.status_code == 200:
        dados.append(resposta.json())
dados
#  status code com "200" é que foi um sucesso a requisição

#  %%

dataset = pd.DataFrame(dados) #  dados é uma lista de dicionários
dataset.to_csv("ceps.csv", sep=";") #  aqui ele está transformando para CSV
#  %%

#  salvar o arquivo di que fiz acima  
#  json.dump serializa (transforma em texto JSON) os dados Python e grava diretamente no arquivo
with open("ceps.json", "w", encoding="utf-8") as open_file:
    json.dump(dados, open_file, indent=4, ensure_ascii=False)
#  dados (primeiro argumento) é o que você quer salvar. No seu caso, é uma lista de dicionários — e isso é perfeitamente serializável em JSON
#  open_file (segundo argumento) é para onde o JSON será escrito
#  indent=4 deixa o JSON bonito/legível (quebras de linha e indentação)
#  ensure_ascii=False mantém caracteres acentuados como estão (sem virar \u00e1, etc.)

#  %%
#  a requisição feita
resposta = requests.get(url)

# %%

print(resposta.json())
# %%

resposta.raw

#  %%

#  mostrando o texto dentro da requsicao 
resposta.text
#  %%

#  se eu sei que o que a API me devolve é no formato de JSON (formato dicionário)
dados = resposta.json()
dados

#   %%

type(dados )