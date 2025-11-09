from flask import Flask, render_template, request, redirect, url_for
from database import db, Maquina, Molde, Checklist
from models import maquinas_iniciais, moldes_iniciais, checklist_padrao
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///prep_mudan_mold.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# --- Inicialização do banco ---
with app.app_context():
    if not os.path.exists('instance'):
        os.makedirs('instance')
    db.create_all()
    if Maquina.query.count() == 0:
        for m in maquinas_iniciais:
            db.session.add(Maquina(**m))
        for m in moldes_iniciais:
            db.session.add(Molde(**m))
        db.session.commit()

@app.route('/')
def index():
    maquinas = Maquina.query.all()
    return render_template('index.html', maquinas=maquinas)

@app.route('/maquina/<int:id>', methods=['GET', 'POST'])
def maquina(id):
    maquina = Maquina.query.get_or_404(id)
    checklist_itens = Checklist.query.filter_by(maquina_id=id).all()

    if request.method == 'POST':
        for item in checklist_itens:
            item.status = str(item.id) in request.form
        db.session.commit()
        return redirect(url_for('index'))

    # cria checklist padrão se não existir
    if not checklist_itens:
        for item in checklist_padrao:
            db.session.add(Checklist(maquina_id=id, item=item))
        db.session.commit()
        checklist_itens = Checklist.query.filter_by(maquina_id=id).all()

    return render_template('maquina.html', maquina=maquina, checklist=checklist_itens)

@app.route('/molde/<int:id>')
def molde(id):
    molde = Molde.query.get_or_404(id)
    problemas = [p.strip() for p in molde.problemas_comuns.split(',')]
    return render_template('molde.html', molde=molde, problemas=problemas)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')

