from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import date
from database import inicializar_bd, obtener_ventas, asientos_ocupados, guardar_venta
from validacion import validar_venta

app = Flask(__name__)
app.secret_key = "cambia-esta-clave-local"

inicializar_bd()


@app.route("/")
def inicio():
    return render_template("index.html", total_ventas=len(obtener_ventas()))


@app.route("/boletos")
def boletos():
    fecha = request.args.get("fecha", date.today().isoformat())
    if not fecha or fecha < date.today().isoformat():
        flash("Selecciona una fecha de viaje válida, igual o posterior a hoy.", "error")
        fecha = date.today().isoformat()
    ocupados = asientos_ocupados(fecha)
    return render_template("boletos.html", fecha=fecha, ocupados=ocupados, hoy=date.today().isoformat())


@app.route("/venta", methods=["GET", "POST"])
def venta():
    if request.method == "POST":
        datos = {
            "fecha_viaje": request.form.get("fecha_viaje", "").strip(),
            "asiento": request.form.get("asiento", "").strip(),
            "nombre": request.form.get("nombre", "").strip()
        }
        error = validar_venta(datos, asientos_ocupados(datos["fecha_viaje"]))
        if error:
            flash(error, "error")
            return render_template(
                "venta.html", datos=datos, hoy=date.today().isoformat(),
                ocupados=asientos_ocupados(datos["fecha_viaje"]) if datos["fecha_viaje"] else []
            )
        guardar_venta(datos["fecha_viaje"], int(datos["asiento"]), datos["nombre"])
        flash("Boleto registrado correctamente.", "exito")
        return redirect(url_for("vendidos"))

    fecha = request.args.get("fecha", date.today().isoformat())
    asiento = request.args.get("asiento", "")
    return render_template("venta.html", datos={"fecha_viaje": fecha, "asiento": asiento, "nombre": ""},
                           hoy=date.today().isoformat(), ocupados=asientos_ocupados(fecha))


@app.route("/vendidos")
def vendidos():
    return render_template("vendidos.html", ventas=obtener_ventas())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
