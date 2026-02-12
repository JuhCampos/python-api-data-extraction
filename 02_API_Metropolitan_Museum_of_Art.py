#  %%
import requests #  para realizar requisições na web
import json #  para tratar listas/dicionários para arquivos JSON
import pandas as pd

# %%
url = "https://collectionapi.metmuseum.org/public/collection/v1/objects"

resp = requests.get(url)
df = pd.DataFrame(resp.json())

# %%
df.to_csv("Teste_da_API.csv", sep=";", index=False)

# %%
