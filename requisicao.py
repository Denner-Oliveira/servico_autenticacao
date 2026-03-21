import requests

url = 'http://localhost:5000'

autentica = ('admin','123')

#EXEMPLO DE REQUISIÇÃO GET COM AUTENTICAÇÃO DO TIPO BASIC
req = requests.get(url,auth=autentica)

print(req.status_code)


#EXEMPLO DE REQUISIÇÃO GET COM AUTENTICAÇÃO BEARER -> VAI NO HEADER DA REQUISIÇÃO
headers = {
    'Authorization':'Bearer TOKENHAHAHAHA'
}

req = requests.get(url,headers=headers)

print(req.status_code)