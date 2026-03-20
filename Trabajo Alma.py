import tkinter as tk
from tkinter import ttk 
from tkinter import messagebox

# listas para almacenar datos
trabajadores = []
visitantes = []
compras = []

# ventana principal
ventana = tk.Tk()
ventana.withdraw() 
ventana.title("Sistema de Ejercicios")
ventana.geometry("1200x1500")
ventana.configure(bg="#000000")

# Login
def ventana_login():

    login = tk.Toplevel()
    login.title("Login")
    login.geometry("300x200")
    login.configure(bg="#000000")

    tk.Label(login, text="Usuario", bg="#000000", fg="white").pack(pady=5)
    entrada_usuario = tk.Entry(login)
    entrada_usuario.pack()

    tk.Label(login, text="Contraseña", bg="#000000", fg="white").pack(pady=5)
    entrada_password = tk.Entry(login, show="*")
    entrada_password.pack()

    USUARIO = "admin"
    PASSWORD = "1234"

    def validar():

      if (entrada_usuario.get() == USUARIO and
        entrada_password.get() == PASSWORD):

        login.destroy()
        ventana.deiconify()  

      else:
        messagebox.showerror("Error", "Datos incorrectos")
        ventana.destroy()  

    tk.Button(
        login,
        text="Iniciar sesión",
        bg="#51e169",
        fg="white",
        command=validar
    ).pack(pady=15)

#metodo

def crear_boton(texto, comando):
    tk.Button(
        ventana,
        text=texto,
        font=("arial", 12, "bold"),
        bg="#51e169",
        fg="white",
        activebackground="#1e8635",
        width=35,
        pady=5,
        relief="raised",
        command=comando
    ).pack(pady=5)

def abrir_ejercicio1():

    v = tk.Toplevel()
    v.title("Aumento de Sueldos")
    v.geometry("800x500")
    v.configure(bg="#000000")

    tk.Label(v, text="Nombre",padx=20, pady=5).pack()
    entrada_nombre = tk.Entry(v)
    entrada_nombre.pack()

    tk.Label(v, text="Sueldo básico",padx=20, pady=5).pack()
    entrada_sueldo = tk.Entry(v)
    entrada_sueldo.pack()

    resultado = tk.Label(v, text="")
    resultado.pack(pady=10)

    # FUNCION LOGICA
    def calcular():

        try:
            nombre = entrada_nombre.get()
            sueldo = float(entrada_sueldo.get())

            if sueldo < 4000:
                aumento = sueldo * 0.15
            elif sueldo <= 7000:
                aumento = sueldo * 0.10
            else:
                aumento = sueldo * 0.08

            nuevo = sueldo + aumento

            trabajadores.append((nombre, nuevo))

            resultado.config(text=f"Nuevo sueldo: {nuevo:.2f}")

        except ValueError:
            messagebox.showerror("Error", "Ingrese datos válidos")
            v.destroy()

    tk.Button(v, text="Calcular",bg="#51e169", fg="white", activebackground="#1e8635",pady=5,padx=10,command=calcular).pack()


def abrir_ejercicio2():

    v = tk.Toplevel()
    v.title("Parque de Diversiones")
    v.geometry("800x500")
    v.configure(bg="#000000")

    tk.Label(v, text="Nombre",padx=20, pady=5).pack()
    nombre = tk.Entry(v)
    nombre.pack()

    tk.Label(v, text="Edad",padx=20, pady=5).pack()
    edad = tk.Entry(v)
    edad.pack()

    tk.Label(v, text="Juegos usados",padx=20, pady=5).pack()
    juegos = tk.Entry(v)
    juegos.pack()

    resultado = tk.Label(v, text="")
    resultado.pack(pady=10)

    def calcular():
        try:
            e = int(edad.get())
            j = int(juegos.get())

            total = j * 50

            if e < 10:
                total *= 0.75
            elif e <= 17:
                total *= 0.90

            visitantes.append((nombre.get(), total))

            resultado.config(text=f"Total a pagar: {total}")

        except ValueError:
            messagebox.showerror("Error", "Datos inválidos")
            v.destroy()

    tk.Button(v, text="Calcular pago",bg="#51e169", fg="white", activebackground="#1e8635",command=calcular).pack()



def abrir_ejercicio3():
    v = tk.Toplevel()
    v.title("Descuentos por Mes")
    v.geometry("800x500")
    v.configure(bg="#000000")

    tk.Label(v, text="Nombre del cliente",padx=20, pady=5).pack()
    nombre = tk.Entry(v)
    nombre.pack()

    tk.Label(v, text="Mes de compra",padx=20, pady=5).pack()
    mes = tk.Entry(v)
    mes.pack()

    tk.Label(v, text="Importe de compra",padx=20, pady=5).pack()
    importe = tk.Entry(v)
    importe.pack()

    resultado = tk.Label(v, text="")
    resultado.pack(pady=10)

    def calcular():
        try:
            m = mes.get().lower()
            total = float(importe.get())

            if m == "octubre":
                total *= 0.85
            elif m == "diciembre":
                total *= 0.80
            elif m == "julio":
                total *= 0.90

            compras.append((nombre.get(), total))

            resultado.config(text=f"Total final: {total}")

        except ValueError:
            messagebox.showerror("Error", "Datos inválidos")
            v.destroy()

    tk.Button(v, text="Calcular",bg="#51e169", fg="white", activebackground="#1e8635",command=calcular).pack()

def abrir_ejercicio4():
    v = tk.Toplevel()
    v.title("Validar número < 10")
    v.geometry("800x500")
    v.configure(bg="#000000")

    intentos = [0]

    tk.Label(v, text="Ingrese un número",padx=20, pady=5).pack()

    entrada = tk.Entry(v)
    entrada.pack()

    resultado = tk.Label(v, text="")
    resultado.pack()

    def validar():
        try:
            n = int(entrada.get())
            intentos[0] += 1

            if n < 10:
                resultado.config(
                    text=f"Número correcto: {n}\nIntentos: {intentos[0]}"
                )
            else:
                messagebox.showerror("Error", "Debe ser menor que 10")

        except ValueError:
            messagebox.showerror("Error", "Ingrese número válido")
            v.destroy()

    tk.Button(v, text="Validar",bg="#51e169", fg="white", activebackground="#1e8635",command=validar).pack()


def abrir_ejercicio5():
    v = tk.Toplevel()
    v.title("Número en rango (0,20)")
    v.geometry("800x500")
    v.configure(bg="#000000")

    tk.Label(v, text="Ingrese número",padx=20, pady=5).pack()

    entrada = tk.Entry(v)
    entrada.pack()

    resultado = tk.Label(v, text="")
    resultado.pack()

    def validar():
        try:
            n = int(entrada.get())

            if 0 < n < 20:
                resultado.config(text=f"Número válido: {n}")
            else:
                messagebox.showerror("Error", "Número fuera de rango")

        except ValueError:
            messagebox.showerror("Error", "Ingrese número válido")
            v.destroy()

    tk.Button(v, text="Validar",bg="#51e169", fg="white", activebackground="#1e8635",command=validar).pack()


def abrir_ejercicio6():

    v = tk.Toplevel()
    v.title("Registro de Intentos")
    v.geometry("800x500")
    v.configure(bg="#000000")

    intentos = []

    tk.Label(v, text="Ingrese número (0-20)",padx=20, pady=5).pack()

    entrada = tk.Entry(v)
    entrada.pack()

    resultado = tk.Label(v, text="",pady=10)
    resultado.pack()

    def validar():
        try:
            n = int(entrada.get())
            intentos.append(n)

            if 0 < n < 20:
                resultado.config(
                    text=f"Número válido: {n}\nIntentos: {len(intentos)}\nHistorial: {intentos}"
                )
            else:
                messagebox.showerror("Error", "Número fuera de rango")

        except ValueError:
            messagebox.showerror("Error", "Dato inválido")
            v.destroy()

def abrir_ejercicio7():
    v = tk.Toplevel()
    v.title("Suma de enteros")
    v.geometry("800x500")
    v.configure(bg="#000000")

    tk.Label(v, text="Ingrese n",padx=20, pady=5).pack()
    entrada = tk.Entry(v)
    entrada.pack()

    resultado = tk.Label(v, text="",pady=10)
    resultado.pack()

    def calcular():
        try:
            n = int(entrada.get())

            if n <= 0:
                raise ValueError

            suma = sum(range(1, n+1))

            resultado.config(text=f"Suma total: {suma}")

        except ValueError:
            messagebox.showerror("Error", "Ingrese número positivo")
            v.destroy()

    tk.Button(v, text="Calcular",bg="#51e169", fg="white", activebackground="#1e8635",command=calcular).pack()


def abrir_ejercicio8():

    v = tk.Toplevel()
    v.title("Suma acumulativa")
    v.geometry("800x500")
    v.configure(bg="#000000")

    numeros = []

    tk.Label(v, text="Ingrese número (0 para terminar)",padx=20, pady=5).pack()

    entrada = tk.Entry(v)
    entrada.pack()

    resultado = tk.Label(v, text="",pady=10)
    resultado.pack()

    def agregar():

        try:
            n = int(entrada.get())

            if n == 0:
                resultado.config(
                    text=f"Lista: {numeros}\nCantidad: {len(numeros)}\nSuma: {sum(numeros)}"
                )
            else:
                numeros.append(n)
                resultado.config(text=f"Suma acumulada: {sum(numeros)}")

        except ValueError:
            messagebox.showerror("Error", "Número inválido")
            v.destroy()

    tk.Button(v, text="Agregar",bg="#51e169", fg="white", activebackground="#1e8635",command=agregar).pack()


def abrir_ejercicio9():

    v = tk.Toplevel()
    v.title("Suma hasta superar 100")
    v.geometry("800x500")
    v.configure(bg="#000000")

    numeros = []

    tk.Label(v, text="Ingrese número",padx=20, pady=5).pack()

    entrada = tk.Entry(v)
    entrada.pack()

    resultado = tk.Label(v, text="",pady=10)
    resultado.pack()

    def agregar():

        try:
            n = int(entrada.get())
            numeros.append(n)

            suma = sum(numeros)

            if suma > 100:
                resultado.config(
                    text=f"Suma final: {suma}\nCantidad: {len(numeros)}\nLista: {numeros}"
                )
            else:
                resultado.config(text=f"Suma parcial: {suma}")

        except ValueError:
            messagebox.showerror("Error", "Número inválido")
            v.destroy()

    tk.Button(v, text="Agregar",bg="#51e169", fg="white", activebackground="#1e8635",command=agregar).pack()

def abrir_ejercicio10():

    v = tk.Toplevel()
    v.title("Pago de trabajadores")
    v.geometry("800x500")
    v.configure(bg="#000000")

    tk.Label(v, text="Nombre",padx=20, pady=5).pack()
    nombre = tk.Entry(v)
    nombre.pack()

    tk.Label(v, text="Horas normales",padx=20, pady=5).pack()
    horas_n = tk.Entry(v)
    horas_n.pack()

    tk.Label(v, text="Pago por hora",padx=20, pady=5).pack()
    pago_h = tk.Entry(v)
    pago_h.pack()

    tk.Label(v, text="Horas extras",padx=20, pady=5).pack()
    horas_e = tk.Entry(v)
    horas_e.pack()

    tk.Label(v, text="Número de hijos",padx=20, pady=5).pack()
    hijos = tk.Entry(v)
    hijos.pack()

    resultado = tk.Label(v, text="",pady=10)
    resultado.pack()

    def calcular():
        try:
            hn = float(horas_n.get())
            ph = float(pago_h.get())
            he = float(horas_e.get())
            h = int(hijos.get())

            pago_normal = hn * ph
            pago_extra = he * (ph * 1.5)
            bono = h * 0.5

            total = pago_normal + pago_extra + bono

            trabajadores.append((nombre.get(), total))

            resultado.config(text=f"Pago total: {total}")

        except ValueError:
            messagebox.showerror("Error", "Datos inválidos")
            v.destroy()

    tk.Button(v, text="Calcular pago",bg="#51e169", fg="white", activebackground="#1e8635",command=calcular).pack()

def crear_menu_principal():

    crear_boton ("1. Aumento de sueldos", abrir_ejercicio1)
    crear_boton ("2. Sistema de pago a parque de diversiones", abrir_ejercicio2)
    crear_boton ("3. sistemas de descuento por mes", abrir_ejercicio3)
    crear_boton ("4. Validacion de numero menor que 10", abrir_ejercicio4)
    crear_boton ("5. Validacion de numero dentro de un rango", abrir_ejercicio5)
    crear_boton ("6. Registro de intentos de validacion", abrir_ejercicio6)
    crear_boton ("7. Calculo de suma de numeros enteros", abrir_ejercicio7)
    crear_boton ("8. sistema de suma acumuativa", abrir_ejercicio8)
    crear_boton ("9. suma de numeros hasta superar un limite", abrir_ejercicio9)
    crear_boton ("10. Sistema de pago de trabajores", abrir_ejercicio10)

crear_menu_principal()
ventana_login()
try:
    ventana.mainloop()
except KeyboardInterrupt:
    print("Interrupción de teclado detectada. Cerrando aplicación...")
    ventana.destroy()