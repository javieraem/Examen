from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def inicio():
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    nombre = None
    edad = None
    cantidad_tarros = None
    total_sin_descuento = None
    total_a_pagar = None
    monto_descuento = None

    if request.method == 'POST':
        try:
            nombre = request.form.get('nombre', '').strip()
            edad = int(request.form.get('edad', '0'))
            cantidad_tarros = int(request.form.get('tarros', '0'))

            precio_tarro = 9000
            total_sin_descuento = cantidad_tarros * precio_tarro

            if edad < 18:
                descuento = 0
            elif 18 <= edad <= 30:
                descuento = 0.15
            else:
                descuento = 0.25

            monto_descuento = total_sin_descuento * descuento
            total_a_pagar = total_sin_descuento - monto_descuento

        except ValueError:
            nombre = None

    return render_template(
        'ejercicio1.html',
        nombre=nombre,
        total_sin_descuento=total_sin_descuento,
        monto_descuento=monto_descuento,
        total_a_pagar=total_a_pagar
    )


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = None

    if request.method == 'POST':
        usuario = request.form.get('usuario', '').strip()
        password = request.form.get('password', '').strip()

        if usuario == 'juan' and password == 'admin':
            mensaje = 'Bienvenido administrador juan'
        elif usuario == 'pepe' and password == 'user':
            mensaje = 'Bienvenido usuario pepe'
        else:
            mensaje = 'Usuario o contraseña incorrectos'

    return render_template('ejercicio2.html', mensaje=mensaje)


if __name__ == '__main__':
    app.run(debug=True)


