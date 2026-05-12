# Vault Pipe Docker 2.0

Eliminate hardcoded credentials from scripts and config files. Centrally manage SSH keys, passwords, and API tokens using HashiCorp Vault, then consume them on-demand in your automation.

## How it works

```
.env (Vault addr/token)
        |
        v
  +----------+       +--------+       +----------+
  | Vault    | ----> | Python | ----> |  Linux   |
  | (secrets)|  API  | script |  SSH  | servers  |
  +----------+       +--------+       +----------+
```

A lightweight Vault dev server runs via Docker Compose. Your Python script authenticates with a token, fetches secrets, and uses them to connect to targets (SSH, telnet,  etc.) — no plaintext files, no hardcoded passwords.

## Prerequisites

- Docker + Docker Compose
- Python 3.8+

## Quick start

```bash
# 1. Start Vault
docker compose --env-file .env up -d

# 2. Prepare Python environment
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 3. Store a secret (example: SSH credentials)
curl -sk \
  -H "X-Vault-Token: root" \
  --request POST \
  --data '{"data": {"ip": "192.168.1.1", "username": "admin", "password": "secret123"}}' \
  "http://localhost:8200/v1/infraestrutura/data/controladora-unifi"

# 4. Run
python app.py
```

## Configuration (`.env`)

| Variable | Purpose |
|---|---|
| `VAULT_URL` | Vault server address (e.g. `http://localhost:8200`) |
| `VAULT_TOKEN` | Authentication token |
| `VAULT_SECRET_PATH` | Path to the secret in Vault |
| `VAULT_VERSION` | Vault Docker image tag |
| `VAULT_PORT` | Host port mapped to Vault (8200) |
| `VAULT_ROOT_TOKEN` | Dev root token (container only) |

## Extending

Call `vault_connection()` from your own scripts to get a dict of secrets, or use `ssh_execute(ip, user, password)` to run remote commands. Add new connectors in `app.py` following the same pattern.
