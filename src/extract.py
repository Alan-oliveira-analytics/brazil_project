import requests
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

url_deputado = "https://dadosabertos.camara.leg.br/api/v2/deputados"



def extract_data(url:str, output_file:str) -> list:

    all_data = []

    page = 1

    output_path = BASE_DIR / "data" / output_file

    output_path.parent.mkdir(parents=True, exist_ok=True)

    while True:

        params = {
            "pagina": page,
            "itens": 100
        }

        response = requests.get(url, params=params)
        data = response.json()

        if not data["dados"]:
            break

        all_data.extend(data["dados"])

        page += 1

        print(page)


    with open(output_path, "w") as f:
        json.dump(all_data, f, indent=4)


    if response.status_code == 200:
        return all_data
    
    elif not all_data:
        raise Exception('No data found for the given URL.')
    

    else:
        raise Exception(f'Error {response.status_code}: {response.text}')




data = extract_data(url_deputado, output_file="deputado.json")


def extract_data_expenses(url: str, output_file: str) -> list:
    return ""


for x in data:
    print(x["id"])




response = requests.get(url_deputado)
data = response.json()
len(data["dados"])