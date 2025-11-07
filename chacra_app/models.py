from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Cultivo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    tipo = db.Column(db.String(50), nullable=False)  # Ej: "Manzana", "Pera"
    variedad = db.Column(db.String(100), nullable=False)  # Ej: "Red Delicious"
    superficie = db.Column(db.Float, nullable=True)  # En hectáreas
    cantidad_plantas = db.Column(db.Integer, nullable=True)
    produccion_estimada = db.Column(db.Float, nullable=True)  # En toneladas
    fecha_plantacion = db.Column(db.Date, nullable=True)
    estado = db.Column(db.String(50), nullable=True)  # Ej: "En producción"
    notas = db.Column(db.Text, nullable=True)
    descripcion = db.Column(db.Text, nullable=True)
    imagen = db.Column(db.String(100), nullable=True)
    meses_cosecha = db.Column(db.String(100))

class Trabajador(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    rol = db.Column(db.String(100))

class Infraestructura(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.String(200))
    imagen = db.Column(db.String(100))

class TareaAgricola(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    tipo = db.Column(db.String(50), nullable=False)
    fecha_programada = db.Column(db.Date, nullable=False)
    fecha_realizada = db.Column(db.Date, nullable=True)
    sector = db.Column(db.String(100), nullable=False)
    trabajador_id = db.Column(db.Integer, db.ForeignKey('trabajador.id'), nullable=True)
    estado = db.Column(db.String(20), nullable=False)
    notas = db.Column(db.Text, nullable=True)

    # Campos extra para raleo
    variedad_fruta = db.Column(db.String(50), nullable=True)
    cantidad_eliminada = db.Column(db.String(50), nullable=True)
    metodo_raleo = db.Column(db.String(50), nullable=True)

    trabajador = db.relationship('Trabajador', backref=db.backref('tareas', lazy=True))