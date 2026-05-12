# Vault Docker 2.0

Gerenciamento de credenciais com HashiCorp Vault + autenticação automatizada em serviços (UniFi Ubiquiti).

## Visão geral

O projeto sobe uma instância dev do Vault via Docker Compose e utiliza a API REST para obter secrets armazenados. As credenciais recuperadas são usadas para realizar login automático em controladores UniFi, servindo como base para automação de infraestrutura.

## Pré-requisitos

- Docker e Docker Compose
- Python 3.8+

## Passo a passo

```bash
# 1. Clone e entre no diretório
cd vault-docker-2.0

# 2. Configure as variáveis de ambiente
cp .env.example .env
# Edite .env com seus valores (URL, token, path do secret, UNIFI_URL)

# 3. Inicie o Vault
docker compose --env-file .env up -d

# 4. Crie o ambiente virtual e instale as dependências
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 5. Popule um secret no Vault (exemplo)
curl -sk \
  -H "X-Vault-Token: $VAULT_TOKEN" \
  --request POST \
  --data '{"data": {"username": "admin", "password": "senha123"}}' \
  "$VAULT_URL/v1/infraestrutura/data/Example-host"

# 6. Execute o script
python app.py
```

## Variáveis de ambiente (.env)

| Variável | Descrição |
|---|---|
| `VAULT_URL` | URL do Vault (ex: `http://localhost:8200`) |
| `VAULT_TOKEN` | Token de autenticação do Vault |
| `VAULT_SECRET_PATH` | Caminho do secret no Vault |
| `UNIFI_URL` | URL do controlador UniFi (ex: `https://unifi:8443`) |
