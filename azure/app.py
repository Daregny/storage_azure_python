from flask import Flask, render_template, request, redirect, url_for, flash
from azure.storage.blob import BlobServiceClient
from flasgger import Swagger
import os
import re

app = Flask(__name__)
app.secret_key = 'adicione_uma_chave_secreta_aqui'
Swagger(app)

# Configurações do Azure Storage
AZURE_CONNECTION_STRING = os.getenv('AZURE_CONNECTION_STRING', 'adicione_a_string_de_conexao_aqui')
CONTAINER_NAME = os.getenv('AZURE_CONTAINER_NAME', 'adicione_o_nome_do_container_aqui')
blob_service_client = BlobServiceClient.from_connection_string(AZURE_CONNECTION_STRING)

@app.route('/')
def index():
    return render_template('index.html')

def sanitize_filename(filename):
    # Remove caracteres inválidos para Azure Blob
    filename = re.sub(r'[^a-zA-Z0-9\-_.]', '_', filename)
    return filename

@app.route('/upload', methods=['POST'])
def upload_file():
    """
    Upload de arquivo para Azure Blob Storage
    ---
    consumes:
      - multipart/form-data
    parameters:
      - name: file
        in: formData
        type: file
        required: true
        description: Arquivo para upload
    responses:
      200:
        description: Upload realizado com sucesso
      400:
        description: Falha no upload
    """
    if 'file' not in request.files:
        flash('Nenhum arquivo selecionado')
        return redirect(url_for('index'))
    file = request.files['file']
    if file.filename == '':
        flash('Nenhum arquivo selecionado')
        return redirect(url_for('index'))
    try:
        safe_filename = sanitize_filename(file.filename)
        blob_client = blob_service_client.get_blob_client(container=CONTAINER_NAME, blob=safe_filename)
        blob_client.upload_blob(file, overwrite=True)
        flash('Arquivo enviado com sucesso!')
    except Exception as e:
        flash(f'Erro ao enviar arquivo: {str(e)}')
    return redirect(url_for('index'))

@app.route('/containers', methods=['GET'])
def list_containers():
    """
    Lista os nomes dos containers do Azure Blob Storage
    ---
    responses:
      200:
        description: Lista de containers
        schema:
          type: object
          properties:
            containers:
              type: array
              items:
                type: string
    """
    try:
        containers = [c['name'] for c in blob_service_client.list_containers()]
        return {"containers": containers}, 200
    except Exception as e:
        return {"error": str(e)}, 500

if __name__ == '__main__':
    app.run(debug=True)
