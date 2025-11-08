from wtforms import Form, StringField, IntegerField, RadioField, SelectMultipleField, widgets
from wtforms import validators

class DatosForm(Form):
    nombre = StringField("Nombre del Cliente", [validators.DataRequired(message="Campo obligatorio")])
    direccion = StringField("Dirección", [validators.DataRequired(message="Campo obligatorio")])
    telefono = StringField("Teléfono", [validators.DataRequired(message="Campo obligatorio")])
    cantidad = IntegerField("Número de Pizzas", [validators.DataRequired(message="Campo obligatorio")])

    tamano = RadioField("Tamaño de Pizza", choices=[
        ('chica', 'Chica $40'),
        ('mediana', 'Mediana $80'),
        ('grande', 'Grande $120')
    ])

    ingredientes = SelectMultipleField("Ingredientes", choices=[
        ('jamon', 'Jamón $10'),
        ('piña', 'Piña $10'),
        ('champiñones', 'Champiñones $10')
    ], option_widget=widgets.CheckboxInput(), widget=widgets.ListWidget(prefix_label=False))
