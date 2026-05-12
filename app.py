import requests
import urllib3
from dotenv import load_dotenv
import os

# carrega variáveis do .env
load_dotenv()

VAULT_URL = os.getenv("VAULT_URL")
VAULT_TOKEN = os.getenv("VAULT_TOKEN")
VAULT_SECRET_PATH = os.getenv("VAULT_SECRET_PATH")


headers = {
    "X-Vault-Token": VAULT_TOKEN
}

url = f"{VAULT_URL}/v1/{VAULT_SECRET_PATH}"

response = requests.get(url, headers=headers)

data = response.json()["data"]["data"]


# Integration with unifi controller

def unifi_integration():
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    session = requests.Session()
    session.verify = False

    login_payload = {
        "username": data["username"],
        "password": data["password"],
        "url": data["url"]
    }

    login_resp = session.post(
        f"{data['url']}/api/login",
        json=login_payload
    )

    if login_resp.status_code == 200:
        #print("Login UniFi OK!")
        #sites = session.get(f"{data['url']}/api/self/sites").json()

        # Dev tools - just testing 
        try:
            print(VAULT_SECRET_PATH)
            print("IP:", data["ip"])
            print("Usuário:", data["username"])
            print("Senha:", data["password"])
            print("url", data["url"])
        except:
            print("Um dos dados não está disponível")
    else:
        print("Falha login UniFi:", login_resp.status_code, login_resp.text)


# Running
unifi_integration()