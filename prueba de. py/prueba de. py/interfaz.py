import math
import random
import time
import tkinter as tk


FONDO = "#09090f"
COLORES = ["#d12709", "#ff4800", "#fc0000", "#ff4b03", "#c44b2d"]
DURACION = {"juntar": 10.5, "quedarse": 5.2, "dispersar": 0.9, "esperar": 0.9}
ORDEN_FASES = ["juntar", "quedarse", "dispersar", "esperar"]
INTERVALO_MS = 16
CANTIDAD_ESTRELLAS = 800


class Interfaz(tk.Frame):
    def __init__(self, master, al_volver):
        super().__init__(master, bg=FONDO)
        self.al_volver = al_volver
        self.estrellas = []
        self.fase = "juntar"
        self.inicio_fase = time.perf_counter()
        self.after_id = None

        barra = tk.Frame(self, bg=FONDO)
        barra.pack(fill="x", padx=24, pady=(18, 8))

        tk.Button(
            barra,
            text="←  Inicio",
            command=self._volver,
            font=("Segoe UI", 10),
            fg="#d8cfd5",
            bg=FONDO,
            activeforeground="white",
            activebackground="#19151c",
            relief="flat",
            cursor="hand2",
            bd=0,
            padx=10,
            pady=6,
        ).pack(side="left")

        tk.Label(
            barra,
            text="CORAZÓN DE ESTRELLAS",
            font=("Segoe UI", 10, "bold"),
            fg="#e8dce2",
            bg=FONDO,
        ).pack(side="right", padx=8)

        self.canvas = tk.Canvas(
            self,
            bg=FONDO,
            highlightthickness=0,
            bd=0,
        )
        self.canvas.pack(fill="both", expand=True, padx=16, pady=(0, 16))
        self.canvas.update_idletasks()
        self._crear_estrellas()
        self.after_id = self.after(0, self._animar)

    def _crear_estrellas(self):
        ancho = max(self.canvas.winfo_width(), 1)
        alto = max(self.canvas.winfo_height(), 1)

        for _ in range(CANTIDAD_ESTRELLAS):
            angulo = random.uniform(0, 2 * math.pi)
            hx = 16 * math.sin(angulo) ** 3
            hy = (
                13 * math.cos(angulo)
                - 5 * math.cos(2 * angulo)
                - 2 * math.cos(3 * angulo)
                - math.cos(4 * angulo)
            )
            escala = (
                1.0 if random.random() < 0.55
                else math.sqrt(random.random()) * 0.92
            )
            color = random.choice(COLORES)
            item = self.canvas.create_oval(
                0, 0, 0, 0, fill=color, outline=color
            )
            estrella = {
                "corazon": (hx * escala, hy * escala),
                "dispersa": self._posicion_aleatoria(ancho, alto),
                "color": color,
                "tamano": random.randint(2, 5),
                "item": item,
            }
            self.estrellas.append(estrella)

    @staticmethod
    def _posicion_aleatoria(ancho, alto):
        return (
            random.uniform(-ancho * 0.46, ancho * 0.46),
            random.uniform(-alto * 0.46, alto * 0.46),
        )

    @staticmethod
    def _suavizar(progreso):
        return progreso ** 3 * (
            progreso * (progreso * 6 - 15) + 10
        )

    def _animar(self):
        self.after_id = None
        ahora = time.perf_counter()
        progreso = min((ahora - self.inicio_fase) / DURACION[self.fase], 1)

        if progreso >= 1:
            siguiente = ORDEN_FASES[
                (ORDEN_FASES.index(self.fase) + 1) % len(ORDEN_FASES)
            ]
            self.fase = siguiente
            self.inicio_fase = ahora
            if siguiente == "dispersar":
                ancho = max(self.canvas.winfo_width(), 1)
                alto = max(self.canvas.winfo_height(), 1)
                for estrella in self.estrellas:
                    estrella["dispersa"] = self._posicion_aleatoria(
                        ancho, alto
                    )
            progreso = 0

        if self.fase == "juntar":
            formado = self._suavizar(progreso)
        elif self.fase == "quedarse":
            formado = 1
        elif self.fase == "dispersar":
            formado = 1 - self._suavizar(progreso)
        else:
            formado = 0

        ancho = self.canvas.winfo_width()
        alto = self.canvas.winfo_height()
        centro_x = ancho / 2
        centro_y = alto / 2
        escala_corazon = min(ancho, alto) / 42
        latido = 1 + 0.03 * math.sin(ahora * 3)

        for estrella in self.estrellas:
            dx, dy = estrella["dispersa"]
            cx, cy = estrella["corazon"]
            x = dx + (cx * escala_corazon * latido - dx) * formado
            y = dy + (cy * escala_corazon * latido - dy) * formado
            radio = estrella["tamano"] / 2
            self.canvas.coords(
                estrella["item"],
                centro_x + x - radio,
                centro_y - y - radio,
                centro_x + x + radio,
                centro_y - y + radio,
            )

        self.after_id = self.after(INTERVALO_MS, self._animar)

    def _volver(self):
        self.detener()
        self.al_volver()

    def detener(self):
        if self.after_id is not None:
            self.after_cancel(self.after_id)
            self.after_id = None
