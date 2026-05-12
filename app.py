import requests
import urllib3
from dotenv import load_dotenv
import os

# carrega variáveis do .env
load_dotenv()

VAULT_URL = os.getenv("VAULT_URL")
VAULT_TOKEN = os.getenv("VAULT_TOKEN")
VAULT_SECRET_PATH = os.getenv("VAULT_SECRET_PATH")


def vault_connection():
    headers = {
        "X-Vault-Token": VAULT_TOKEN
    }

    url = f"{VAULT_URL}/v1/{VAULT_SECRET_PATH}"

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        data = response.json().get("data", {}).get("data", {})

        return data

    except requests.exceptions.RequestException as e:
        print("Erro na requisição ao Vault:", e)
        return None
    except ValueError:
        print("Erro ao interpretar JSON do Vault")
        return None


def debug_print(data):
    if not data:
        print("Sem dados do Vault")
        return

    print(VAULT_SECRET_PATH)
    print("IP:", data.get("ip"))
    print("Usuário:", data.get("username"))
    print("Senha:", data.get("password"))
    print("URL:", data.get("url"))


data = vault_connection()
debug_print(data)