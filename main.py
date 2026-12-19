
import customtkinter as ctk

from motor import diagnosticar, obtener_resultado
from conocimiento import base_conocimiento
import estilos


class PCExpert(ctk.CTk):

    def __init__(self):
        super().__init__()

        # Configuracion de ventana
        self.title("PC EXPERT | Sistema Experto")
        self.geometry("1150x720")
        self.minsize(950, 620)
        self.configure(fg_color=estilos.FONDO)

        self.respuestas = {}
        self.pregunta_actual = 0

        self.preguntas = [
            ("¿La computadora enciende correctamente?", "enciende"),
            ("¿La computadora muestra imagen?", "imagen"),
            ("¿El sistema operativo inicia correctamente?", "arranque"),
            ("¿La computadora funciona demasiado lenta?", "lenta"),
            ("¿La computadora se calienta demasiado?", "calienta"),
            ("¿La computadora se reinicia sola?", "reinicia"),
            ("¿La computadora tiene conexion a Internet?", "internet"),
            ("¿La computadora reproduce sonido?", "sonido")
        ]

        self.crear_estructura()
        self.mostrar_inicio()

    # ==========================================
    # ESTRUCTURA PRINCIPAL
    # ==========================================

    def crear_estructura(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=235,
            corner_radius=0,
            fg_color=estilos.PANEL
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        self.contenido = ctk.CTkFrame(
            self,
            fg_color=estilos.FONDO,
            corner_radius=0
        )
        self.contenido.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.crear_menu()

    # ==========================================
    # MENU LATERAL
    # ==========================================

    def crear_menu(self):

        logo = ctk.CTkLabel(
            self.sidebar,
            text="PC EXPERT",
            font=("Arial", 25, "bold"),
            text_color=estilos.AZUL_CLARO
        )
        logo.pack(pady=(35, 5))

        subtitulo = ctk.CTkLabel(
            self.sidebar,
            text="SISTEMA DE DIAGNOSTICO",
            font=("Arial", 10),
            text_color=estilos.GRIS
        )
        subtitulo.pack(pady=(0, 35))

        self.crear_boton_menu(
            "⌂   Inicio",
            self.mostrar_inicio
        )

        self.crear_boton_menu(
            "⌕   Diagnostico",
            self.iniciar_diagnostico
        )

        self.crear_boton_menu(
            "▤   Conocimiento",
            self.mostrar_conocimiento
        )

        self.crear_boton_menu(
            "▣   Historial",
            self.mostrar_historial
        )

        self.crear_boton_menu(
            "✕   Salir",
            self.destroy
        )

        estado = ctk.CTkFrame(
            self.sidebar,
            fg_color=estilos.TARJETA,
            corner_radius=12
        )
        estado.pack(
            side="bottom",
            fill="x",
            padx=15,
            pady=20
        )

        ctk.CTkLabel(
            estado,
            text="●  SISTEMA ACTIVO",
            text_color=estilos.VERDE,
            font=("Arial", 12, "bold")
        ).pack(pady=15)

    def crear_boton_menu(self, texto, comando):

        boton = ctk.CTkButton(
            self.sidebar,
            text=texto,
            command=comando,
            anchor="w",
            height=45,
            corner_radius=9,
            fg_color="transparent",
            hover_color=estilos.TARJETA,
            text_color=estilos.BLANCO,
            font=("Arial", 14)
        )

        boton.pack(fill="x", padx=15, pady=5)

    # ==========================================
    # LIMPIAR CONTENIDO
    # ==========================================

    def limpiar_contenido(self):

        for widget in self.contenido.winfo_children():
            widget.destroy()

    # ==========================================
    # PANTALLA DE INICIO
    # ==========================================

    def mostrar_inicio(self):

        self.limpiar_contenido()

        ctk.CTkLabel(
            self.contenido,
            text="Panel principal",
            font=("Arial", 30, "bold"),
            text_color=estilos.BLANCO
        ).pack(anchor="w", padx=35, pady=(35, 5))

        ctk.CTkLabel(
            self.contenido,
            text="Bienvenido a PC EXPERT",
            font=("Arial", 16),
            text_color=estilos.GRIS
        ).pack(anchor="w", padx=35)

        # Tarjetas informativas

        tarjetas = ctk.CTkFrame(
            self.contenido,
            fg_color="transparent"
        )
        tarjetas.pack(fill="x", padx=25, pady=30)

        datos = [
            ("REGLAS DE DIAGNOSTICO",
             str(len(base_conocimiento)),
             "Reglas disponibles"),

            ("SISTEMA",
             "ACTIVO",
             "Motor de inferencia"),

            ("MODULO",
             "PC",
             "Diagnostico tecnico")
        ]

        for titulo, valor, descripcion in datos:

            tarjeta = ctk.CTkFrame(
                tarjetas,
                fg_color=estilos.TARJETA,
                corner_radius=15
            )

            tarjeta.pack(
                side="left",
                expand=True,
                fill="both",
                padx=8
            )

            ctk.CTkLabel(
                tarjeta,
                text=titulo,
                font=("Arial", 11, "bold"),
                text_color=estilos.GRIS
            ).pack(pady=(20, 8))

            ctk.CTkLabel(
                tarjeta,
                text=valor,
                font=("Arial", 24, "bold"),
                text_color=estilos.AZUL_CLARO
            ).pack(pady=5)

            ctk.CTkLabel(
                tarjeta,
                text=descripcion,
                font=("Arial", 11),
                text_color=estilos.BLANCO
            ).pack(pady=(5, 20))

        # Panel de bienvenida

        panel = ctk.CTkFrame(
            self.contenido,
            fg_color=estilos.PANEL,
            corner_radius=18
        )
        panel.pack(fill="x", padx=35, pady=15)

        ctk.CTkLabel(
            panel,
            text="DIAGNOSTICO INTELIGENTE",
            font=("Arial", 23, "bold"),
            text_color=estilos.AZUL_CLARO
        ).pack(anchor="w", padx=25, pady=(25, 10))

        ctk.CTkLabel(
            panel,
            text=(
                "Identifica posibles fallas en tu computadora "
                "mediante preguntas y reglas de conocimiento."
            ),
            font=("Arial", 14),
            text_color=estilos.BLANCO,
            wraplength=650,
            justify="left"
        ).pack(anchor="w", padx=25, pady=5)

        ctk.CTkButton(
            panel,
            text="INICIAR DIAGNOSTICO",
            command=self.iniciar_diagnostico,
            height=48,
            width=240,
            fg_color=estilos.AZUL,
            hover_color="#105DB8",
            font=("Arial", 14, "bold")
        ).pack(anchor="w", padx=25, pady=25)

    # ==========================================
    # DIAGNOSTICO INTERACTIVO
    # ==========================================

    def iniciar_diagnostico(self):

        self.respuestas = {}
        self.pregunta_actual = 0

        self.mostrar_pregunta()

    def mostrar_pregunta(self):

        self.limpiar_contenido()

        pregunta, clave = self.preguntas[self.pregunta_actual]

        total = len(self.preguntas)
        numero = self.pregunta_actual + 1

        ctk.CTkLabel(
            self.contenido,
            text="Diagnostico de computadora",
            font=("Arial", 27, "bold"),
            text_color=estilos.BLANCO
        ).pack(anchor="w", padx=35, pady=(35, 10))

        ctk.CTkLabel(
            self.contenido,
            text=f"PREGUNTA {numero} DE {total}",
            font=("Arial", 13, "bold"),
            text_color=estilos.AZUL_CLARO
        ).pack(anchor="w", padx=35, pady=10)

        progreso = ctk.CTkProgressBar(
            self.contenido,
            width=600,
            progress_color=estilos.AZUL
        )
        progreso.pack(anchor="w", padx=35, pady=10)
        progreso.set(numero / total)

        panel = ctk.CTkFrame(
            self.contenido,
            fg_color=estilos.TARJETA,
            corner_radius=18
        )
        panel.pack(
            fill="x",
            padx=35,
            pady=35
        )

        ctk.CTkLabel(
            panel,
            text="ANALISIS DEL EQUIPO",
            font=("Arial", 12, "bold"),
            text_color=estilos.GRIS
        ).pack(pady=(35, 15))

        ctk.CTkLabel(
            panel,
            text=pregunta,
            font=("Arial", 22, "bold"),
            text_color=estilos.BLANCO,
            wraplength=650
        ).pack(padx=25, pady=25)

        botones = ctk.CTkFrame(
            panel,
            fg_color="transparent"
        )
        botones.pack(pady=(10, 35))

        ctk.CTkButton(
            botones,
            text="SI",
            width=150,
            height=48,
            fg_color=estilos.AZUL,
            hover_color="#105DB8",
            font=("Arial", 15, "bold"),
            command=lambda: self.responder(True)
        ).pack(side="left", padx=12)

        ctk.CTkButton(
            botones,
            text="NO",
            width=150,
            height=48,
            fg_color="#34445A",
            hover_color="#465A73",
            font=("Arial", 15, "bold"),
            command=lambda: self.responder(False)
        ).pack(side="left", padx=12)

        ctk.CTkButton(
            self.contenido,
            text="Cancelar diagnostico",
            command=self.mostrar_inicio,
            fg_color="transparent",
            hover_color=estilos.TARJETA,
            text_color=estilos.GRIS
        ).pack(pady=10)

    # ==========================================
    # RECIBIR RESPUESTAS
    # ==========================================

    def responder(self, respuesta):

        _, clave = self.preguntas[self.pregunta_actual]

        self.respuestas[clave] = respuesta

        if self.pregunta_actual < len(self.preguntas) - 1:

            self.pregunta_actual += 1
            self.mostrar_pregunta()

        else:

            codigo = diagnosticar(self.respuestas)
            self.mostrar_resultado(codigo)

    # ==========================================
    # MOSTRAR RESULTADOS
    # ==========================================

    def mostrar_resultado(self, codigo):

        self.limpiar_contenido()

        resultado = obtener_resultado(codigo)

        ctk.CTkLabel(
            self.contenido,
            text="Resultado del diagnostico",
            font=("Arial", 28, "bold"),
            text_color=estilos.BLANCO
        ).pack(anchor="w", padx=35, pady=(35, 25))

        panel = ctk.CTkFrame(
            self.contenido,
            fg_color=estilos.TARJETA,
            corner_radius=18
        )
        panel.pack(fill="x", padx=35, pady=10)

        ctk.CTkLabel(
            panel,
            text="DIAGNOSTICO COMPLETADO",
            font=("Arial", 13, "bold"),
            text_color=estilos.VERDE
        ).pack(anchor="w", padx=25, pady=(25, 15))

        ctk.CTkLabel(
            panel,
            text="FALLA IDENTIFICADA",
            font=("Arial", 12, "bold"),
            text_color=estilos.GRIS
        ).pack(anchor="w", padx=25, pady=5)

        ctk.CTkLabel(
            panel,
            text=resultado["falla"],
            font=("Arial", 22, "bold"),
            text_color=estilos.AZUL_CLARO,
            wraplength=650
        ).pack(anchor="w", padx=25, pady=10)

        ctk.CTkLabel(
            panel,
            text="RECOMENDACION TECNICA",
            font=("Arial", 12, "bold"),
            text_color=estilos.GRIS
        ).pack(anchor="w", padx=25, pady=(15, 5))

        ctk.CTkLabel(
            panel,
            text=resultado["solucion"],
            font=("Arial", 15),
            text_color=estilos.BLANCO,
            wraplength=650,
            justify="left"
        ).pack(anchor="w", padx=25, pady=(5, 25))

        ctk.CTkButton(
            self.contenido,
            text="REALIZAR OTRO DIAGNOSTICO",
            command=self.iniciar_diagnostico,
            width=260,
            height=48,
            fg_color=estilos.AZUL,
            hover_color="#105DB8",
            font=("Arial", 13, "bold")
        ).pack(pady=25)

        ctk.CTkButton(
            self.contenido,
            text="VOLVER AL INICIO",
            command=self.mostrar_inicio,
            fg_color="transparent",
            hover_color=estilos.TARJETA,
            text_color=estilos.GRIS
        ).pack()

    # ==========================================
    # BASE DE CONOCIMIENTO
    # ==========================================

    def mostrar_conocimiento(self):

        self.limpiar_contenido()

        ctk.CTkLabel(
            self.contenido,
            text="Base de conocimiento",
            font=("Arial", 28, "bold"),
            text_color=estilos.BLANCO
        ).pack(anchor="w", padx=35, pady=30)

        contenedor = ctk.CTkScrollableFrame(
            self.contenido,
            fg_color=estilos.FONDO
        )
        contenedor.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        for codigo, datos in base_conocimiento.items():

            tarjeta = ctk.CTkFrame(
                contenedor,
                fg_color=estilos.TARJETA,
                corner_radius=12
            )
            tarjeta.pack(fill="x", padx=8, pady=8)

            ctk.CTkLabel(
                tarjeta,
                text=datos["falla"],
                font=("Arial", 16, "bold"),
                text_color=estilos.AZUL_CLARO
            ).pack(anchor="w", padx=18, pady=(15, 5))

            ctk.CTkLabel(
                tarjeta,
                text=datos["solucion"],
                font=("Arial", 13),
                text_color=estilos.BLANCO,
                wraplength=650,
                justify="left"
            ).pack(anchor="w", padx=18, pady=(5, 15))

    # ==========================================
    # HISTORIAL
    # ==========================================

    def mostrar_historial(self):

        self.limpiar_contenido()

        ctk.CTkLabel(
            self.contenido,
            text="Historial de diagnosticos",
            font=("Arial", 28, "bold"),
            text_color=estilos.BLANCO
        ).pack(anchor="w", padx=35, pady=30)

        ctk.CTkLabel(
            self.contenido,
            text="El historial de sesiones se incorporara en una proxima etapa.",
            font=("Arial", 15),
            text_color=estilos.GRIS
        ).pack(anchor="w", padx=35, pady=10)


# ==========================================
# EJECUTAR APLICACION
# ==========================================

if __name__ == "__main__":

    aplicacion = PCExpert()
    aplicacion.mainloop()
