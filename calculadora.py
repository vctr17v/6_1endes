import tkinter as tk
from tkinter import messagebox

import pytest

from operaciones import division, multiplicacion, resta, suma


class ResultadoPlugin:
    def __init__(self):
        self.pasadas = 0
        self.falladas = 0
        self.nombres_pasadas = []
        self.nombres_falladas = []

    def pytest_runtest_logreport(self, report):
        if report.when != "call":
            return

        nombre = report.nodeid.split("::")[-1]
        if report.passed:
            self.pasadas += 1
            self.nombres_pasadas.append(nombre)
        elif report.failed:
            self.falladas += 1
            self.nombres_falladas.append(nombre)


class CalculadoraApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Actividad 6_1 - Calculadora")
        self.root.geometry("460x520")
        self.root.configure(bg="#f7f3e9")

        self.color_fondo = "#f7f3e9"
        self.color_tarjeta = "#fffaf0"
        self.color_primario = "#1f4e5f"
        self.color_secundario = "#2d6a4f"
        self.color_texto = "#2b2d42"
        self.fuente_titulo = ("Georgia", 16, "bold")
        self.fuente_normal = ("Trebuchet MS", 11)
        self.fuente_boton = ("Trebuchet MS", 11, "bold")

        self.operacion_actual = None

        self._crear_widgets()

    def _crear_widgets(self):
        titulo = tk.Label(
            self.root,
            text="Calculadora Basica",
            bg=self.color_fondo,
            fg=self.color_primario,
            font=self.fuente_titulo,
            pady=10,
        )
        titulo.pack(fill="x")

        frame_principal = tk.Frame(self.root, bg=self.color_fondo, padx=12, pady=6)
        frame_principal.pack(fill="both", expand=True)

        frame_entrada = tk.Frame(
            frame_principal,
            padx=10,
            pady=10,
            bg=self.color_tarjeta,
            highlightbackground="#ddd4bf",
            highlightthickness=1,
        )
        frame_entrada.pack(fill="x", pady=(0, 10))

        tk.Label(
            frame_entrada,
            text="Numero A:",
            bg=self.color_tarjeta,
            fg=self.color_texto,
            font=self.fuente_normal,
        ).grid(row=0, column=0, sticky="w")
        self.entrada_a = tk.Entry(frame_entrada, font=self.fuente_normal, bd=1, relief="solid")
        self.entrada_a.grid(row=0, column=1, sticky="ew", padx=6)

        tk.Label(
            frame_entrada,
            text="Numero B:",
            bg=self.color_tarjeta,
            fg=self.color_texto,
            font=self.fuente_normal,
        ).grid(row=1, column=0, sticky="w")
        self.entrada_b = tk.Entry(frame_entrada, font=self.fuente_normal, bd=1, relief="solid")
        self.entrada_b.grid(row=1, column=1, sticky="ew", padx=6)

        frame_entrada.grid_columnconfigure(1, weight=1)

        frame_operaciones = tk.Frame(
            frame_principal,
            padx=10,
            pady=8,
            bg=self.color_tarjeta,
            highlightbackground="#ddd4bf",
            highlightthickness=1,
        )
        frame_operaciones.pack(fill="x", pady=(0, 10))

        estilo_boton = {
            "font": self.fuente_boton,
            "fg": "#ffffff",
            "bg": self.color_primario,
            "activebackground": "#163744",
            "activeforeground": "#ffffff",
            "bd": 0,
            "cursor": "hand2",
        }

        tk.Button(frame_operaciones, text="+", width=8, command=lambda: self._seleccionar_operacion("+"), **estilo_boton)\
            .grid(row=0, column=0, padx=4, pady=4)
        tk.Button(frame_operaciones, text="-", width=8, command=lambda: self._seleccionar_operacion("-"), **estilo_boton)\
            .grid(row=0, column=1, padx=4, pady=4)
        tk.Button(frame_operaciones, text="*", width=8, command=lambda: self._seleccionar_operacion("*"), **estilo_boton)\
            .grid(row=0, column=2, padx=4, pady=4)
        tk.Button(frame_operaciones, text="/", width=8, command=lambda: self._seleccionar_operacion("/"), **estilo_boton)\
            .grid(row=0, column=3, padx=4, pady=4)

        tk.Button(frame_operaciones, text="=", width=12, command=self.calcular, **estilo_boton)\
            .grid(row=1, column=0, columnspan=2, padx=4, pady=8)

        tk.Button(
            frame_operaciones,
            text="Pruebas",
            width=12,
            command=self.ejecutar_pruebas,
            font=self.fuente_boton,
            fg="#ffffff",
            bg=self.color_secundario,
            activebackground="#1f4a37",
            activeforeground="#ffffff",
            bd=0,
            cursor="hand2",
        )\
            .grid(row=1, column=2, columnspan=2, padx=4, pady=8)

        self.label_operacion = tk.Label(
            frame_principal,
            text="Operacion seleccionada: ninguna",
            padx=10,
            pady=4,
            bg=self.color_fondo,
            fg=self.color_texto,
            font=self.fuente_normal,
        )
        self.label_operacion.pack(fill="x")

        self.pantalla = tk.Text(
            frame_principal,
            height=14,
            width=50,
            font=("Consolas", 10),
            bd=1,
            relief="solid",
            bg="#fffef8",
            fg=self.color_texto,
        )
        self.pantalla.pack(fill="both", expand=True, padx=0, pady=(4, 10))

        self.pantalla.tag_configure("ok", foreground="green")
        self.pantalla.tag_configure("fail", foreground="red")
        self.pantalla.tag_configure("normal", foreground="black")

        self._escribir_pantalla("Listo para calcular. Selecciona una operacion.")

    def _seleccionar_operacion(self, simbolo):
        self.operacion_actual = simbolo
        self.label_operacion.config(text=f"Operacion seleccionada: {simbolo}")

    def _leer_entradas(self):
        try:
            a = float(self.entrada_a.get())
            b = float(self.entrada_b.get())
        except ValueError:
            raise ValueError("Debes introducir numeros validos")
        return a, b

    def _escribir_pantalla(self, texto):
        self.pantalla.delete("1.0", tk.END)
        self.pantalla.insert(tk.END, texto)

    def _escribir_lineas_coloreadas(self, lineas):
        self.pantalla.delete("1.0", tk.END)
        for texto, tag in lineas:
            self.pantalla.insert(tk.END, f"{texto}\n", tag)

    def calcular(self):
        if not self.operacion_actual:
            messagebox.showerror("Error", "Selecciona una operacion antes de pulsar =")
            return

        try:
            a, b = self._leer_entradas()

            if self.operacion_actual == "+":
                resultado = suma(a, b)
            elif self.operacion_actual == "-":
                resultado = resta(a, b)
            elif self.operacion_actual == "*":
                resultado = multiplicacion(a, b)
            elif self.operacion_actual == "/":
                resultado = division(a, b)
            else:
                messagebox.showerror("Error", "Operacion no valida")
                return

            self._escribir_lineas_coloreadas([(f"Resultado: {resultado}", "ok")])

        except Exception as ex:
            self._escribir_lineas_coloreadas([(f"Error: {ex}", "fail")])

    def ejecutar_pruebas(self):
        plugin = ResultadoPlugin()
        codigo = pytest.main(["-q", "test_operaciones.py"], plugins=[plugin])

        total = plugin.pasadas + plugin.falladas
        lineas = []

        for nombre in plugin.nombres_pasadas:
            lineas.append((f"{nombre}: correcta", "ok"))
        for nombre in plugin.nombres_falladas:
            lineas.append((f"{nombre}: fallida", "fail"))

        lineas.append(("", "normal"))
        lineas.append((f"Pruebas correctas: {plugin.pasadas}", "ok"))
        lineas.append((f"Pruebas fallidas: {plugin.falladas}", "fail"))

        if plugin.falladas == 0 and total > 0:
            lineas.append((f"Resultado final: {plugin.pasadas}/{total} pruebas correctas", "ok"))
        else:
            lineas.append((f"Resultado final: {plugin.pasadas}/{total} pruebas correctas", "fail"))

        lineas.append((f"Codigo de salida pytest: {codigo}", "normal"))

        self._escribir_lineas_coloreadas(lineas)


if __name__ == "__main__":
    root = tk.Tk()
    app = CalculadoraApp(root)
    root.mainloop()
