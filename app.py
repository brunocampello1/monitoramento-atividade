from flask import Flask, render_template, request, redirect, url_for, jsonify
from models import db, Habito, RegistroHabito, Tarefa, Subtarefa
from datetime import date, timedelta, datetime
from sqlalchemy import text
from sqlalchemy.orm import joinedload

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()

    # Auto-migração do SQLite para o campo de ordenação
    try:
        existing_columns = [row[1] for row in db.session.execute(text("PRAGMA table_info(tarefa);"))]
        if 'ordem' not in existing_columns:
            db.session.execute(text("ALTER TABLE tarefa ADD COLUMN ordem INTEGER DEFAULT 0 NOT NULL"))
            tarefas = db.session.execute(text("SELECT id FROM tarefa ORDER BY id")).fetchall()
            for idx, (tarefa_id,) in enumerate(tarefas):
                db.session.execute(text("UPDATE tarefa SET ordem = :ordem WHERE id = :id"), {'ordem': idx, 'id': tarefa_id})
            db.session.commit()
    except Exception:
        db.session.rollback()

# ==========================================
# MÓDULO: HÁBITOS
# ==========================================
@app.route('/')
def habitos():
    lista_habitos = Habito.query.options(joinedload(Habito.registros)).order_by(Habito.nome).all()
    hoje = date.today()
    dias = [hoje - timedelta(days=i) for i in range(6, -1, -1)]
    return render_template('habitos.html', habitos=lista_habitos, dias=dias)

@app.route('/add_habito', methods=['POST'])
def add_habito():
    nome = request.form.get('nome')
    if nome:
        novo_habito = Habito(nome=nome)
        db.session.add(novo_habito)
        db.session.commit()
    return redirect(url_for('habitos'))

@app.route('/toggle_habito/<int:habito_id>/<data_str>', methods=['POST'])
def toggle_habito(habito_id, data_str):
    data_obj = datetime.strptime(data_str, '%Y-%m-%d').date()
    registro = RegistroHabito.query.filter_by(habito_id=habito_id, data=data_obj).first()

    if registro:
        registro.concluido = not registro.concluido
    else:
        registro = RegistroHabito(habito_id=habito_id, data=data_obj, concluido=True)
        db.session.add(registro)

    db.session.commit()

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return jsonify({
            'concluido': registro.concluido,
            'data': data_str,
            'habito_id': habito_id
        })

    return redirect(url_for('habitos'))

# NOVO: Rota para excluir hábito
@app.route('/delete_habito/<int:habito_id>', methods=['POST'])
def delete_habito(habito_id):
    habito = Habito.query.get_or_404(habito_id)
    db.session.delete(habito)
    db.session.commit()
    return redirect(url_for('habitos'))

# ==========================================
# MÓDULO: TAREFAS
# ==========================================
@app.route('/tarefas')
def tarefas():
    lista_tarefas = Tarefa.query.options(joinedload(Tarefa.subtarefas)).order_by(Tarefa.ordem).all()
    return render_template('tarefas.html', tarefas=lista_tarefas)

@app.route('/add_tarefa', methods=['POST'])
def add_tarefa():
    titulo = request.form.get('titulo')
    if titulo:
        # Atribui ordem sequencial ao criar nova tarefa
        max_ordem = db.session.query(db.func.max(Tarefa.ordem)).scalar() or 0
        nova_tarefa = Tarefa(titulo=titulo, ordem=(max_ordem + 1))
        db.session.add(nova_tarefa)
        db.session.commit()
    return redirect(url_for('tarefas'))

@app.route('/add_subtarefa/<int:tarefa_id>', methods=['POST'])
def add_subtarefa(tarefa_id):
    descricao = request.form.get('descricao')
    if descricao:
        tarefa = Tarefa.query.get_or_404(tarefa_id)
        ordem_atual = len(tarefa.subtarefas)
        nova_sub = Subtarefa(descricao=descricao, tarefa_id=tarefa.id, ordem=ordem_atual)
        db.session.add(nova_sub)
        db.session.commit()
    return redirect(url_for('tarefas'))

@app.route('/toggle_subtarefa/<int:subtarefa_id>', methods=['POST'])
def toggle_subtarefa(subtarefa_id):
    subtarefa = Subtarefa.query.get_or_404(subtarefa_id)
    subtarefa.concluida = not subtarefa.concluida
    db.session.commit()

    progresso = subtarefa.tarefa.progresso
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return jsonify({
            'subtarefa_id': subtarefa_id,
            'concluida': subtarefa.concluida,
            'tarefa_id': subtarefa.tarefa.id,
            'progresso': progresso
        })

    return redirect(url_for('tarefas'))

# NOVO: Rota para excluir tarefa principal
@app.route('/delete_tarefa/<int:tarefa_id>', methods=['POST'])
def delete_tarefa(tarefa_id):
    tarefa = Tarefa.query.get_or_404(tarefa_id)
    db.session.delete(tarefa)
    db.session.commit()
    return redirect(url_for('tarefas'))

# NOVO: Rota para excluir subtarefa
@app.route('/delete_subtarefa/<int:subtarefa_id>', methods=['POST'])
def delete_subtarefa(subtarefa_id):
    subtarefa = Subtarefa.query.get_or_404(subtarefa_id)
    db.session.delete(subtarefa)
    db.session.commit()
    return redirect(url_for('tarefas'))

# NOVO: Rota para atualizar status da tarefa
@app.route('/update_tarefa_status/<int:tarefa_id>/<status>', methods=['POST'])
def update_tarefa_status(tarefa_id, status):
    tarefa = Tarefa.query.get_or_404(tarefa_id)
    status_validos = ['em-andamento', 'refinamento', 'concluida', 'pendente-base']
    
    if status in status_validos:
        tarefa.status = status
        db.session.commit()
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return jsonify({
            'tarefa_id': tarefa_id,
            'status': tarefa.status,
            'success': True
        })
    
    return redirect(url_for('tarefas'))


@app.route('/reorder_tarefas', methods=['POST'])
def reorder_tarefas():
    data = request.get_json() or {}
    order = data.get('order', [])

    # Espera uma lista de ids
    if not isinstance(order, list):
        return jsonify({'success': False, 'error': 'Formato inválido'}), 400

    try:
        for idx, tarefa_id in enumerate(order):
            tarefa = Tarefa.query.get(tarefa_id)
            if tarefa:
                tarefa.ordem = idx
        db.session.commit()
        return jsonify({'success': True})
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)