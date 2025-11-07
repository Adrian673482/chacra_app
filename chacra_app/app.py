from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from forms import CultivoForm, TrabajadorForm, InfraestructuraForm, TareaAgricolaForm
from models import db, Trabajador, Cultivo, Infraestructura, TareaAgricola
from datetime import date

app = Flask(__name__)
app.config['SECRET_KEY'] = 'chacra123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///chacra.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# ---------- CREAR DB + CARGA INICIAL ----------
with app.app_context():
    db.create_all()

    # Infraestructura inicial
    if not Infraestructura.query.first():
        infra_inicial = [
            Infraestructura(nombre="Galpón de empaque y frío", descripcion="Espacio equipado para clasificar, empacar y refrigerar la fruta.", imagen="galpon.jpg"),
            Infraestructura(nombre="Tractor agrícola", descripcion="Tractor utilizado para labores de labranza, transporte y cosecha.", imagen="tractor.jpg"),
            Infraestructura(nombre="Sistema de riego por goteo", descripcion="Riego eficiente adaptado al cultivo de frutales en Río Colorado.", imagen="riego.jpg")
        ]
        db.session.add_all(infra_inicial)

# ---------- RUTAS ----------

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/cultivo', methods=['GET', 'POST'])
def cultivo():
    form = CultivoForm()

    if form.validate_on_submit():
        nuevo = Cultivo(
            nombre=form.nombre.data,
            tipo=form.tipo.data,
            variedad=form.variedad.data,
            superficie=form.superficie.data,
            cantidad_plantas=form.cantidad_plantas.data,
            produccion_estimada=form.produccion_estimada.data,
            fecha_plantacion=form.fecha_plantacion.data,
            estado=form.estado.data,
            notas=form.notas.data,
            descripcion=form.descripcion.data,
            imagen=form.imagen.data,
            meses_cosecha=form.meses_cosecha.data
        )
        db.session.add(nuevo)
        db.session.commit()
        return redirect(url_for('cultivo'))

    tipo_filtro = request.args.get('tipo', None)
    if tipo_filtro:
        cultivos = Cultivo.query.filter_by(tipo=tipo_filtro).all()
    else:
        cultivos = Cultivo.query.all()

    return render_template('cultivo.html', cultivos=cultivos, form=form, tipo_filtro=tipo_filtro)

meses_cosecha = db.Column(db.String(100), nullable=True)

# ----- TRABAJADORES -----
@app.route('/empleados', methods=['GET', 'POST'])
def empleados():
    form = TrabajadorForm()
    if form.validate_on_submit():
        nuevo = Trabajador(nombre=form.nombre.data, rol=form.rol.data)
        db.session.add(nuevo)
        db.session.commit()
        return redirect(url_for('empleados'))

    empleados_lista = Trabajador.query.all()
    return render_template('empleados.html', empleados=empleados_lista, form=form)

@app.route('/nuevo_trabajador', methods=['GET', 'POST'])
def nuevo_trabajador():
    form = TrabajadorForm()
    if form.validate_on_submit():
        nuevo = Trabajador(nombre=form.nombre.data, rol=form.rol.data)
        db.session.add(nuevo)
        db.session.commit()
        return redirect(url_for('empleados'))
    return render_template('agregar_trabajador.html', form=form)

#----TAREA AGRICOLA----
@app.route('/tareas', methods=['GET', 'POST'])
def tareas():
    form = TareaAgricolaForm()
    form.trabajador_id.choices = [(0, '---')] + [(t.id, t.nombre) for t in Trabajador.query.all()]

    if form.validate_on_submit():
        trabajador_id = form.trabajador_id.data if form.trabajador_id.data != 0 else None
        nueva_tarea = TareaAgricola(
            tipo=form.tipo.data,
            fecha_programada=form.fecha_programada.data,
            fecha_realizada=form.fecha_realizada.data,
            sector=form.sector.data,
            trabajador_id=trabajador_id,
            estado=form.estado.data,
            notas=form.notas.data,
            variedad_fruta=form.variedad_fruta.data if form.tipo.data == 'raleo' else None,
            cantidad_eliminada=form.cantidad_eliminada.data if form.tipo.data == 'raleo' else None,
            metodo_raleo=form.metodo_raleo.data if form.tipo.data == 'raleo' else None
        )
        db.session.add(nueva_tarea)
        db.session.commit()
        return redirect(url_for('tareas'))

    tareas = TareaAgricola.query.order_by(TareaAgricola.fecha_programada.desc()).all()
    return render_template('tareas.html', tareas=tareas, form=form)

# ----- INFRAESTRUCTURA -----
@app.route('/infraestructura', methods=['GET', 'POST'])
def infraestructura():
    form = InfraestructuraForm()
    if form.validate_on_submit():
        nueva = Infraestructura(
            nombre=form.nombre.data,
            descripcion=form.descripcion.data,
            imagen=form.imagen.data
        )
        db.session.add(nueva)
        db.session.commit()
        return redirect(url_for('infraestructura'))

    infra = Infraestructura.query.all()
    return render_template('infraestructura.html', infra=infra, form=form)

# ----- OTROS -----
@app.route('/galeria')
def galeria():
    return render_template('galeria.html')

@app.route('/contacto')
def contacto():
    return render_template('contacto.html')

# ---------- MAIN ----------
if __name__ == '__main__':
    app.run(debug=True)


