import requests
import urllib3
from dotenv import load_dotenv
import os

# carrega variáveis do .env
load_dotenv()

VAULT_URL = os.getenv("VAULT_URL")
VAULT_TOKEN = os.getenv("VAULT_TOKEN")
VAULT_SECRET_PATH = os.getenv("VAULT_SECRET_PATH")
UNIFI_URL = os.getenv("UNIFI_URL")

headers = {
    "X-Vault-Token": VAULT_TOKEN
}

url = f"{VAULT_URL}/v1/{VAULT_SECRET_PATH}"

response = requests.get(url, headers=headers)

data = response.json()["data"]["data"]


#############
# Dev tools #
#############
# print("IP:", data["ip"])
# print("Usuário:", data["username"])
# print("Senha:", data["password"])


# Integration with unifi controller

def unifi_integration():
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    session = requests.Session()
    session.verify = False

    login_payload = {"username": data["username"], "password": data["password"]}
    login_resp = session.post(f"{UNIFI_URL}/api/login", json=login_payload)

    if login_resp.status_code == 200:
        print("Login UniFi OK!")
        sites = session.get(f"{UNIFI_URL}/api/self/sites").json()
        #print("Sites:", sites)
    else:
        print("Falha login UniFi:", login_resp.status_code, login_resp.text)


# Running
unifi_integration()