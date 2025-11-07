from flask_wtf import FlaskForm
from wtforms import SubmitField, StringField, SelectField, FloatField, IntegerField, DateField, TextAreaField
from wtforms.validators import DataRequired, Optional
from flask_sqlalchemy import SQLAlchemy

class InfraestructuraForm(FlaskForm):
    nombre = StringField('Nombre', validators=[DataRequired()])
    descripcion = StringField('Descripción')
    imagen = StringField('Nombre de archivo de imagen')

class CultivoForm(FlaskForm):
    nombre = StringField('Nombre', validators=[DataRequired()])
    tipo = SelectField(
        'Tipo de fruta',
        choices=[('Manzana', 'Manzana'), ('Pera', 'Pera'), ('Cereza', 'Cereza')],
        validators=[DataRequired()]
    )
    variedad = SelectField(
        'Variedad',
        choices=[],
        validators=[DataRequired()]
    )
    superficie = FloatField('Superficie (ha)', validators=[Optional()])
    cantidad_plantas = IntegerField('Cantidad de plantas', validators=[Optional()])
    produccion_estimada = FloatField('Producción estimada (ton)', validators=[Optional()])
    fecha_plantacion = DateField('Fecha de plantación', validators=[Optional()])
    estado = StringField('Estado', validators=[Optional()])
    notas = TextAreaField('Notas', validators=[Optional()])
    descripcion = TextAreaField('Descripción', validators=[Optional()])
    imagen = StringField('Imagen (archivo en static/img)', validators=[Optional()])
    meses_cosecha = StringField('Meses de cosecha')

class TrabajadorForm(FlaskForm):
    nombre = StringField('Nombre', validators=[DataRequired()])
    rol = StringField('Rol', validators=[DataRequired()])
    descripcion = TextAreaField('Descripción')  
    submit = SubmitField('Agregar')

class TareaAgricolaForm(FlaskForm):
    tipo = SelectField(
        'Tipo de tarea',
        choices=[
            ('raleo', 'Raleo'),
            ('poda', 'Poda'),
            ('fertilizacion', 'Fertilización'),
            ('riego', 'Riego'),
            ('control_plagas', 'Control de plagas'),
            ('cosecha', 'Cosecha')
        ],
        validators=[DataRequired()]
    )
    fecha_programada = DateField('Fecha programada', validators=[DataRequired()])
    fecha_realizada = DateField('Fecha realizada', validators=[Optional()])
    sector = StringField('Sector / Lote', validators=[DataRequired()])
    trabajador_id = SelectField('Persona asignada', coerce=int, validators=[DataRequired()])
    estado = SelectField(
        'Estado',
        choices=[
            ('pendiente', 'Pendiente'),
            ('en_proceso', 'En proceso'),
            ('completada', 'Completada')
        ],
        validators=[DataRequired()]
    )
    variedad_fruta = StringField('Variedad de fruta', validators=[Optional()])
    cantidad_eliminada = StringField('Cantidad o % eliminado', validators=[Optional()])
    metodo_raleo = StringField('Método usado', validators=[Optional()])
    notas = TextAreaField('Notas u observaciones', validators=[Optional()])
    submit = SubmitField('Guardar')


