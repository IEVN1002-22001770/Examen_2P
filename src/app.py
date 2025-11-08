from flask import Flask, render_template, request, make_response, jsonify
import forms
from datetime import datetime
import json


app = Flask(__name__)

@app.route('/pizzas', methods=['GET', 'POST'])
def pizzas():
    nombre=""
    direccion=""
    telefono=""
    fecha=datetime.now().strftime("%d-%m-%Y")
    pizzasCookies=[]
    ventasCookies=[]
    total=0

    Elpedido = forms.DatosForm(request.form)

    #Esto es para la cookies
    data_pizzas = request.cookies.get("pizzas")
    data_ventas = request.cookies.get("ventas")
    if data_pizzas:
        pizzasCookies = json.loads(data_pizzas)
    if data_ventas:
        ventasCookies = json.loads(data_ventas)


    if request.method == 'POST' and Elpedido.validate():

        if request.form.get("botonAgregar") == "agregar":
            nombre = Elpedido.nombre.data
            direccion = Elpedido.direccion.data
            telefono = Elpedido.telefono.data
            tamaño = Elpedido.tamano.data
            ingredientes = request.form.getlist("ingredientes")
            cantidad = Elpedido.cantidad.data

            #Aqui se calcula el subtotal
            preciosPizzas = {'chica': 40, 'mediana': 80, 'grande': 120}

            subtotal = (preciosPizzas[tamaño] + len(ingredientes) * 10) * cantidad

            pedidoTempo = {
                "tamano": tamaño,
                "ingredientes": ", ".join(ingredientes),
                "cantidad": cantidad,
                "subtotal": subtotal
            }
            pizzasCookies.append(pedidoTempo)


        elif request.form.get("botonQuitar") == "quitar" and pizzasCookies:
            pizzasCookies.pop()

        elif request.form.get("botonTerminar") == "terminar":
            total = sum(p ["subtotal"] for p in pizzasCookies)
            ventaTempo = {
                "nombre": Elpedido.nombre.data,
                "direccion": Elpedido.direccion.data,
                "telefono": Elpedido.telefono.data,
                "fecha": fecha,
                "total": total
            }

            ventasCookies.append(ventaTempo)
            pizzasCookies = []

            response = make_response(render_template("pizzas.html", form=Elpedido, pizzasTempo=pizzasCookies, ventasTempo=ventasCookies, mensaje=f"Total a pagar: ${total}"))
            response.set_cookie("ventas", json.dumps(ventasCookies))
            response.delete_cookie("pizzas")
            return response


        response = make_response(render_template("pizzas.html", form=Elpedido, pizzasTempo=pizzasCookies, ventasTempo=ventasCookies))
        response.set_cookie("pizzas", json.dumps(pizzasCookies))
        response.set_cookie("ventas", json.dumps(ventasCookies))

        return response
    
    return render_template("pizzas.html", form=Elpedido, pizzasTempo=pizzasCookies, ventasTempo=ventasCookies)

@app.route('/ventas')
def mostrar_ventas():
    data_ventas = request.cookies.get("ventas")
    if not data_ventas:
        return render_template("ventas.html", ventas=[])
    ventasHistorial = json.loads(data_ventas)
    return render_template("ventas.html", ventas=ventasHistorial)


if __name__ == "__main__":
    app.run(debug=True)
