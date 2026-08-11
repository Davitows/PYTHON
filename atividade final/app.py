import sqlite3
import os
import requests
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'chave-super-secreta-troque-em-producao')
app.config['DEBUG'] = False 

DB_PATH = os.path.join(os.path.dirname(__file__), 'database.db')

def get_db():
    """Cria e retorna uma conexão com o banco de dados SQLite."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Cria as tabelas usuarios e tarefas caso não existam."""
    conn = get_db()
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            senha TEXT NOT NULL
        )
    ''')
    cur.execute('''
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descricao TEXT,
            status TEXT NOT NULL DEFAULT 'pendente',
            usuario_id INTEGER NOT NULL,
            FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
        )
    ''')
    conn.commit()
    conn.close()



def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'usuario_id' not in session:
            flash('Você precisa estar logado para acessar essa página.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated


# ---------------------------------------------------------
# AUTENTICAÇÃO
# ---------------------------------------------------------
@app.route('/')
def index():
    if 'usuario_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))


@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        nome = request.form.get('nome', '').strip()
        email = request.form.get('email', '').strip().lower()
        senha = request.form.get('senha', '')

        if not nome or not email or not senha:
            flash('Preencha todos os campos.', 'danger')
            return redirect(url_for('registro'))

        senha_hash = generate_password_hash(senha)

        conn = get_db()
        try:
            conn.execute(
                'INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)',
                (nome, email, senha_hash)
            )
            conn.commit()
            flash('Cadastro realizado com sucesso! Faça login.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Esse e-mail já está cadastrado.', 'danger')
            return redirect(url_for('registro'))
        finally:
            conn.close()

    return render_template('registro.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        senha = request.form.get('senha', '')

        conn = get_db()
        usuario = conn.execute(
            'SELECT * FROM usuarios WHERE email = ?', (email,)
        ).fetchone()
        conn.close()

        if usuario and check_password_hash(usuario['senha'], senha):
            session['usuario_id'] = usuario['id']
            session['usuario_nome'] = usuario['nome']
            flash(f'Bem-vindo(a), {usuario["nome"]}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('E-mail ou senha inválidos.', 'danger')
            return redirect(url_for('login'))

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    flash('Você saiu da sua conta.', 'info')
    return redirect(url_for('login'))


@app.route('/dashboard')
@login_required
def dashboard():
    conn = get_db()
    tarefas = conn.execute(
        'SELECT * FROM tarefas WHERE usuario_id = ? ORDER BY id DESC',
        (session['usuario_id'],)
    ).fetchall()
    conn.close()

    frase = 'Continue firme nas suas tarefas!'
    try:
        resposta = requests.get('https://api.adviceslip.com/advice', timeout=5)
        if resposta.status_code == 200:
            frase = resposta.json().get('slip', {}).get('advice', frase)
    except requests.RequestException:
        pass 

    return render_template('dashboard.html', tarefas=tarefas, frase=frase)


@app.route('/nova_tarefa', methods=['GET', 'POST'])
@login_required
def nova_tarefa():
    if request.method == 'POST':
        titulo = request.form.get('titulo', '').strip()
        descricao = request.form.get('descricao', '').strip()
        status = request.form.get('status', 'pendente')

        if not titulo:
            flash('O título é obrigatório.', 'danger')
            return redirect(url_for('nova_tarefa'))

        conn = get_db()
        conn.execute(
            'INSERT INTO tarefas (titulo, descricao, status, usuario_id) VALUES (?, ?, ?, ?)',
            (titulo, descricao, status, session['usuario_id'])
        )
        conn.commit()
        conn.close()
        flash('Tarefa criada com sucesso!', 'success')
        return redirect(url_for('dashboard'))

    return render_template('form_tarefa.html', tarefa=None)


@app.route('/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar(id):
    conn = get_db()
    tarefa = conn.execute(
        'SELECT * FROM tarefas WHERE id = ? AND usuario_id = ?',
        (id, session['usuario_id'])
    ).fetchone()

    if tarefa is None:
        conn.close()
        flash('Tarefa não encontrada.', 'danger')
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        titulo = request.form.get('titulo', '').strip()
        descricao = request.form.get('descricao', '').strip()
        status = request.form.get('status', 'pendente')

        conn.execute(
            'UPDATE tarefas SET titulo = ?, descricao = ?, status = ? WHERE id = ? AND usuario_id = ?',
            (titulo, descricao, status, id, session['usuario_id'])
        )
        conn.commit()
        conn.close()
        flash('Tarefa atualizada com sucesso!', 'success')
        return redirect(url_for('dashboard'))

    conn.close()
    return render_template('form_tarefa.html', tarefa=tarefa)


@app.route('/excluir/<int:id>')
@login_required
def excluir(id):
    conn = get_db()
    conn.execute(
        'DELETE FROM tarefas WHERE id = ? AND usuario_id = ?',
        (id, session['usuario_id'])
    )
    conn.commit()
    conn.close()
    flash('Tarefa excluída com sucesso!', 'success')
    return redirect(url_for('dashboard'))


@app.route('/api/tarefas/filtro')
@login_required
def filtro_tarefas():
    status = request.args.get('status', 'todas')

    conn = get_db()
    if status == 'todas':
        tarefas = conn.execute(
            'SELECT * FROM tarefas WHERE usuario_id = ? ORDER BY id DESC',
            (session['usuario_id'],)
        ).fetchall()
    else:
        tarefas = conn.execute(
            'SELECT * FROM tarefas WHERE usuario_id = ? AND status = ? ORDER BY id DESC',
            (session['usuario_id'], status)
        ).fetchall()
    conn.close()

    return jsonify([dict(t) for t in tarefas])


@app.route('/progresso')
@login_required
def progresso():
    return render_template('progresso.html')


@app.route('/api/progresso')
@login_required
def api_progresso():
    conn = get_db()
    dados = conn.execute('''
        SELECT status, COUNT(*) as total
        FROM tarefas
        WHERE usuario_id = ?
        GROUP BY status
    ''', (session['usuario_id'],)).fetchall()
    conn.close()

    resultado = {'pendente': 0, 'em andamento': 0, 'concluida': 0}
    for linha in dados:
        resultado[linha['status']] = linha['total']

    return jsonify(resultado)



@app.route('/api/tarefas', methods=['GET'])
@login_required
def api_listar_tarefas():
    conn = get_db()
    tarefas = conn.execute(
        'SELECT * FROM tarefas WHERE usuario_id = ? ORDER BY id DESC',
        (session['usuario_id'],)
    ).fetchall()
    conn.close()
    return jsonify([dict(t) for t in tarefas])


@app.route('/api/tarefas', methods=['POST'])
@login_required
def api_criar_tarefa():
    dados = request.get_json(force=True)
    titulo = dados.get('titulo', '').strip()
    descricao = dados.get('descricao', '').strip()
    status = dados.get('status', 'pendente')

    if not titulo:
        return jsonify({'erro': 'O título é obrigatório.'}), 400

    conn = get_db()
    cur = conn.execute(
        'INSERT INTO tarefas (titulo, descricao, status, usuario_id) VALUES (?, ?, ?, ?)',
        (titulo, descricao, status, session['usuario_id'])
    )
    conn.commit()
    nova_id = cur.lastrowid
    conn.close()
    return jsonify({'mensagem': 'Tarefa criada com sucesso!', 'id': nova_id}), 201


@app.route('/api/tarefas/<int:id>', methods=['PUT'])
@login_required
def api_atualizar_tarefa(id):
    dados = request.get_json(force=True)
    conn = get_db()
    tarefa = conn.execute(
        'SELECT * FROM tarefas WHERE id = ? AND usuario_id = ?',
        (id, session['usuario_id'])
    ).fetchone()

    if tarefa is None:
        conn.close()
        return jsonify({'erro': 'Tarefa não encontrada.'}), 404

    titulo = dados.get('titulo', tarefa['titulo'])
    descricao = dados.get('descricao', tarefa['descricao'])
    status = dados.get('status', tarefa['status'])

    conn.execute(
        'UPDATE tarefas SET titulo = ?, descricao = ?, status = ? WHERE id = ? AND usuario_id = ?',
        (titulo, descricao, status, id, session['usuario_id'])
    )
    conn.commit()
    conn.close()
    return jsonify({'mensagem': 'Tarefa atualizada com sucesso!'})


@app.route('/api/tarefas/<int:id>', methods=['DELETE'])
@login_required
def api_excluir_tarefa(id):
    conn = get_db()
    conn.execute(
        'DELETE FROM tarefas WHERE id = ? AND usuario_id = ?',
        (id, session['usuario_id'])
    )
    conn.commit()
    conn.close()
    return jsonify({'mensagem': 'Tarefa excluída com sucesso!'})


if __name__ == '__main__':
    init_db()
    app.run(debug=False)
