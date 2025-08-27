# Projeto Flask + Azure Storage + Swagger

Este projeto é um exemplo de aplicação Flask para upload de arquivos e listagem de containers no Azure Blob Storage, com documentação interativa via Swagger UI.

## Funcionalidades
- Upload de arquivos para um container do Azure Blob Storage
- Listagem dos containers disponíveis
- Interface Swagger UI para testar e documentar os endpoints

## Endpoints
- `GET /` — Página web para upload de arquivos
- `POST /upload` — Upload de arquivo via formulário
- `GET /containers` — Lista os nomes dos containers do Azure Blob Storage (JSON)
- `GET /apidocs` — Interface Swagger UI

## Como usar
1. Instale as dependências:
   ```powershell
   .venv\Scripts\pip install -r requirements.txt
   ```
2. Configure as variáveis de ambiente:
   - `AZURE_CONNECTION_STRING`: sua connection string do Azure Storage
   - `AZURE_CONTAINER_NAME`: nome do container para upload
3. Execute o app:
   ```powershell
   .venv\Scripts\python.exe app.py
   ```
4. Acesse `http://localhost:5000` para upload ou `http://localhost:5000/apidocs` para Swagger UI

## Observações
- O nome do arquivo é sanitizado para evitar erros no Azure
- Não compartilhe sua connection string publicamente
- O container deve existir previamente no Azure

## Dependências
- Flask
- azure-storage-blob
- flasgger

---
Este projeto é apenas um exemplo educacional. Adapte conforme sua necessidade!
