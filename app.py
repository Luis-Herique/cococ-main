from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# Lista temporária em memória (substitui o MySQL)
usuarios_temporarios = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/salvar_usuario', methods=['POST'])
def salvar_usuario():
    nome = request.form['nome']
    email = request.form['email']
    
    try:
        # Adiciona à lista temporária (simula banco de dados)
        novo_usuario = {
            'id': len(usuarios_temporarios) + 1,
            'nome': nome,
            'email': email,
            'data_cadastro': datetime.now()
        }
        usuarios_temporarios.append(novo_usuario)
        
        return redirect(url_for('sucesso', nome=nome, email=email))
    except Exception as e:
        return f"Erro: {str(e)}"

@app.route('/sucesso')
def sucesso():
    nome = request.args.get('nome', '')
    email = request.args.get('email', '')
    return render_template('sucesso.html', nome=nome, email=email)

@app.route('/tabela')
def tabela():
    try:
        return render_template('tabela.html', usuarios=usuarios_temporarios)
    except Exception as e:
        return f"Erro: {str(e)}"

if __name__ == '__main__':
    app.run(debug=True)