"""
Interfaz gráfica (Tkinter) para el Analizador de Sucesiones.

Presenta una apariencia sobria tipo calculadora matemática y delega
toda la lógica de validación y cálculo al módulo `logica_sucesiones`.
"""

import tkinter as tk
from logica_sucesiones import analizar_sucesion


# Paleta de colores sobria y moderna (fondo claro)
COLOR_FONDO = "#F1F5F9"
COLOR_TARJETA = "#FFFFFF"
COLOR_BORDE = "#CBD5E1"
COLOR_TEXTO = "#0F172A"
COLOR_TEXTO_SUAVE = "#475569"

COLOR_PANTALLA_BG = "#F8FAFC"
COLOR_BOTON_NUM = "#FFFFFF"
COLOR_BOTON_NUM_HOVER = "#E2E8F0"
COLOR_BOTON_ESPACIO = "#E2E8F0"
COLOR_BOTON_ESPACIO_HOVER = "#CBD5E1"
COLOR_BOTON_BORRAR = "#FEE2E2"
COLOR_BOTON_BORRAR_HOVER = "#FECACA"
COLOR_BOTON_BORRAR_TXT = "#991B1B"

COLOR_PRIMARIO = "#1E3A8A"
COLOR_PRIMARIO_HOVER = "#1E40AF"

COLOR_RES_EXITO_BG = "#EFF6FF"
COLOR_RES_EXITO_BORDE = "#2563EB"
COLOR_RES_NEUTRO_BG = "#FFFBEB"
COLOR_RES_NEUTRO_BORDE = "#D97706"
COLOR_RES_ERROR_BG = "#FEF2F2"
COLOR_RES_ERROR_BORDE = "#DC2626"


class AnalizadorSucesionesApp:
    """Ventana principal del Analizador de Sucesiones."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Analizador de Sucesiones")
        self.root.configure(bg=COLOR_FONDO)
        self.root.resizable(False, False)

        # Variables enlazadas a los campos de entrada
        self.var_sucesion = tk.StringVar()
        self.var_n = tk.StringVar()

        self._construir_interfaz()
        self._centrar_ventana()

        # Permitir presionar Enter para analizar directamente
        self.root.bind("<Return>", lambda _evento: self.ejecutar_analisis())

    def _construir_interfaz(self) -> None:
        """Crea y organiza todos los componentes visuales de la calculadora."""
        contenedor = tk.Frame(
            self.root,
            bg=COLOR_TARJETA,
            highlightbackground=COLOR_BORDE,
            highlightthickness=1,
            padx=22,
            pady=20,
        )
        contenedor.pack(padx=18, pady=18, fill="both", expand=True)

        # 1. Título principal
        lbl_titulo = tk.Label(
            contenedor,
            text="ANALIZADOR DE SUCESIONES",
            font=("Segoe UI", 15, "bold"),
            bg=COLOR_TARJETA,
            fg=COLOR_PRIMARIO,
        )
        lbl_titulo.pack(pady=(0, 14))

        # 2. Pantalla de visualización de términos ingresados
        lbl_sucesion = tk.Label(
            contenedor,
            text="Sucesión (separe los números con espacio):",
            font=("Segoe UI", 9, "bold"),
            bg=COLOR_TARJETA,
            fg=COLOR_TEXTO_SUAVE,
            anchor="w",
        )
        lbl_sucesion.pack(fill="x", pady=(0, 4))

        marco_pantalla = tk.Frame(
            contenedor,
            bg=COLOR_PANTALLA_BG,
            highlightbackground=COLOR_BORDE,
            highlightthickness=1,
            padx=8,
            pady=6,
        )
        marco_pantalla.pack(fill="x", pady=(0, 8))

        self.entrada_sucesion = tk.Entry(
            marco_pantalla,
            textvariable=self.var_sucesion,
            font=("Consolas", 14, "bold"),
            bg=COLOR_PANTALLA_BG,
            fg=COLOR_TEXTO,
            bd=0,
            relief="flat",
            insertbackground=COLOR_TEXTO,
        )
        self.entrada_sucesion.pack(fill="x")
        self.entrada_sucesion.focus_set()

        # 3. Botón adicional para borrar el último número ingresado
        btn_borrar = tk.Button(
            contenedor,
            text="Borrar último número",
            font=("Segoe UI", 10, "bold"),
            bg=COLOR_BOTON_BORRAR,
            fg=COLOR_BOTON_BORRAR_TXT,
            activebackground=COLOR_BOTON_BORRAR_HOVER,
            activeforeground=COLOR_BOTON_BORRAR_TXT,
            relief="flat",
            bd=0,
            highlightbackground="#FCA5A5",
            highlightthickness=1,
            cursor="hand2",
            pady=7,
            command=self.borrar_ultimo_numero,
        )
        btn_borrar.pack(fill="x", pady=(0, 12))
        self._aplicar_hover(btn_borrar, COLOR_BOTON_BORRAR, COLOR_BOTON_BORRAR_HOVER)

        # 4. Teclado numérico (0-9 y Espacio)
        marco_teclado = tk.Frame(contenedor, bg=COLOR_TARJETA)
        marco_teclado.pack(fill="x", pady=(0, 14))

        for col in range(3):
            marco_teclado.columnconfigure(col, weight=1, uniform="tecla")

        disposicion_digitos = [
            ("7", 0, 0), ("8", 0, 1), ("9", 0, 2),
            ("4", 1, 0), ("5", 1, 1), ("6", 1, 2),
            ("1", 2, 0), ("2", 2, 1), ("3", 2, 2),
            ("0", 3, 0),
        ]

        for digito, fila, columna in disposicion_digitos:
            btn = tk.Button(
                marco_teclado,
                text=digito,
                font=("Segoe UI", 13, "bold"),
                bg=COLOR_BOTON_NUM,
                fg=COLOR_TEXTO,
                activebackground=COLOR_BOTON_NUM_HOVER,
                activeforeground=COLOR_TEXTO,
                relief="flat",
                bd=0,
                highlightbackground=COLOR_BORDE,
                highlightthickness=1,
                cursor="hand2",
                pady=10,
                command=lambda d=digito: self.agregar_digito(d),
            )
            btn.grid(row=fila, column=columna, padx=4, pady=4, sticky="nsew")
            self._aplicar_hover(btn, COLOR_BOTON_NUM, COLOR_BOTON_NUM_HOVER)

        # Botón Espacio entre números
        btn_espacio = tk.Button(
            marco_teclado,
            text="Espacio",
            font=("Segoe UI", 11, "bold"),
            bg=COLOR_BOTON_ESPACIO,
            fg=COLOR_TEXTO,
            activebackground=COLOR_BOTON_ESPACIO_HOVER,
            activeforeground=COLOR_TEXTO,
            relief="flat",
            bd=0,
            highlightbackground=COLOR_BORDE,
            highlightthickness=1,
            cursor="hand2",
            pady=10,
            command=self.agregar_espacio,
        )
        btn_espacio.grid(row=3, column=1, columnspan=2, padx=4, pady=4, sticky="nsew")
        self._aplicar_hover(btn_espacio, COLOR_BOTON_ESPACIO, COLOR_BOTON_ESPACIO_HOVER)

        # 5. Campo para ingresar el valor de n y botón ANALIZAR
        marco_n = tk.Frame(contenedor, bg=COLOR_TARJETA)
        marco_n.pack(fill="x", pady=(0, 12))

        lbl_n = tk.Label(
            marco_n,
            text="Valor de n:",
            font=("Segoe UI", 11, "bold"),
            bg=COLOR_TARJETA,
            fg=COLOR_TEXTO,
        )
        lbl_n.pack(side="left", padx=(0, 10))

        self.entrada_n = tk.Entry(
            marco_n,
            textvariable=self.var_n,
            font=("Consolas", 12, "bold"),
            bg=COLOR_PANTALLA_BG,
            fg=COLOR_TEXTO,
            justify="center",
            width=10,
            relief="flat",
            highlightbackground=COLOR_BORDE,
            highlightthickness=1,
        )
        self.entrada_n.pack(side="left", ipady=5)

        btn_analizar = tk.Button(
            marco_n,
            text="ANALIZAR",
            font=("Segoe UI", 11, "bold"),
            bg=COLOR_PRIMARIO,
            fg="#FFFFFF",
            activebackground=COLOR_PRIMARIO_HOVER,
            activeforeground="#FFFFFF",
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=20,
            pady=7,
            command=self.ejecutar_analisis,
        )
        btn_analizar.pack(side="right", fill="x", expand=True, padx=(12, 0))
        self._aplicar_hover(btn_analizar, COLOR_PRIMARIO, COLOR_PRIMARIO_HOVER)

        # 6. Área de resultados destacados
        self.marco_resultado = tk.Frame(
            contenedor,
            bg=COLOR_PANTALLA_BG,
            highlightbackground=COLOR_BORDE,
            highlightthickness=2,
            padx=14,
            pady=12,
        )
        self.marco_resultado.pack(fill="x", pady=(4, 0))

        self.lbl_res_titulo = tk.Label(
            self.marco_resultado,
            text="Resultados",
            font=("Segoe UI", 10, "bold"),
            bg=COLOR_PANTALLA_BG,
            fg=COLOR_TEXTO_SUAVE,
            anchor="w",
        )
        self.lbl_res_titulo.pack(fill="x", pady=(0, 6))

        self.lbl_res_contenido = tk.Label(
            self.marco_resultado,
            text=(
                "Ingrese al menos 3 términos y el valor de n.\n"
                "Luego presione ANALIZAR.\n\n"
                "Resultados: Tipo, d o r, a_n y S_n."
            ),
            font=("Segoe UI", 10),
            bg=COLOR_PANTALLA_BG,
            fg=COLOR_TEXTO_SUAVE,
            justify="left",
            anchor="nw",
            wraplength=340,
        )
        self.lbl_res_contenido.pack(fill="x")

    def _aplicar_hover(self, boton: tk.Button, color_normal: str, color_hover: str) -> None:
        """Cambia suavemente el fondo del botón al pasar el cursor."""
        boton.bind("<Enter>", lambda _e: boton.configure(bg=color_hover))
        boton.bind("<Leave>", lambda _e: boton.configure(bg=color_normal))

    def _centrar_ventana(self) -> None:
        """Centra la ventana en la pantalla sin bloquear su ajuste automático de altura."""
        self.root.update_idletasks()
        ancho = self.root.winfo_reqwidth()
        alto = self.root.winfo_reqheight()
        pos_x = (self.root.winfo_screenwidth() // 2) - (ancho // 2)
        pos_y = (self.root.winfo_screenheight() // 2) - (alto // 2)
        self.root.geometry(f"+{pos_x}+{pos_y}")

    def agregar_digito(self, digito: str) -> None:
        """Agrega un dígito (0 al 9) a la pantalla de la sucesión."""
        texto_actual = self.var_sucesion.get()
        self.var_sucesion.set(texto_actual + digito)
        self.entrada_sucesion.icursor(tk.END)

    def agregar_espacio(self) -> None:
        """Agrega un espacio para separar el siguiente número de la sucesión."""
        texto_actual = self.var_sucesion.get()
        if texto_actual and not texto_actual.endswith(" "):
            self.var_sucesion.set(texto_actual + " ")
        self.entrada_sucesion.icursor(tk.END)

    def borrar_ultimo_numero(self) -> None:
        """Elimina el último número completo ingresado en la sucesión."""
        texto_actual = self.var_sucesion.get().rstrip(" ,")
        if not texto_actual:
            self.var_sucesion.set("")
            return

        # Buscar el último separador (espacio o coma) para eliminar solo el último término
        ultimo_sep = max(texto_actual.rfind(" "), texto_actual.rfind(","))
        if ultimo_sep == -1:
            nuevo_texto = ""
        else:
            nuevo_texto = texto_actual[:ultimo_sep].rstrip(" ,")

        self.var_sucesion.set(nuevo_texto)
        self.entrada_sucesion.icursor(tk.END)

    def _mostrar_resultado(self, titulo: str, texto: str, fondo: str, borde: str, color_texto: str) -> None:
        """Actualiza el panel de resultados con el estilo correspondiente."""
        self.marco_resultado.configure(bg=fondo, highlightbackground=borde)
        self.lbl_res_titulo.configure(text=titulo, bg=fondo, fg=borde)
        self.lbl_res_contenido.configure(text=texto, bg=fondo, fg=color_texto)

    def ejecutar_analisis(self) -> None:
        """Obtiene las entradas, ejecuta la lógica y muestra los resultados."""
        texto_sucesion = self.var_sucesion.get()
        texto_n = self.var_n.get()

        try:
            resultado = analizar_sucesion(texto_sucesion, texto_n)
        except ValueError as error:
            self._mostrar_resultado(
                titulo="Error de validación",
                texto=str(error),
                fondo=COLOR_RES_ERROR_BG,
                borde=COLOR_RES_ERROR_BORDE,
                color_texto="#991B1B",
            )
            return

        if resultado["tipo"] == "Ninguna":
            self._mostrar_resultado(
                titulo="Resultado del análisis",
                texto=resultado["mensaje"],
                fondo=COLOR_RES_NEUTRO_BG,
                borde=COLOR_RES_NEUTRO_BORDE,
                color_texto="#92400E",
            )
            return

        n = resultado["n"]
        lineas = [
            f"Tipo: {resultado['tipo']}.",
            f"{resultado['parametro_nombre']}: {resultado['parametro_simbolo']} = {resultado['parametro_valor']}.",
            f"Término {n}: a_{n} = {resultado['a_n']}.",
            f"Suma: S_{n} = {resultado['s_n']}.",
        ]
        self._mostrar_resultado(
            titulo="Resultado del análisis",
            texto="\n".join(lineas),
            fondo=COLOR_RES_EXITO_BG,
            borde=COLOR_RES_EXITO_BORDE,
            color_texto=COLOR_TEXTO,
        )


def main() -> None:
    """Punto de entrada de la aplicación."""
    root = tk.Tk()
    AnalizadorSucesionesApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
