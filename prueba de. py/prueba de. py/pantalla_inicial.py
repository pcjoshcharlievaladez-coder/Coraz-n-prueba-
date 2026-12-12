import tkinter as tk

FONDO = "#09090f"
ROSA = "#ff496c"
TEXTO = "#f7f2f4"
SECUNDARIO = "#aaa1aa"

class PantallaInicial(tk.Frame):
    def __init__(self, master, al_comenzar):
        super().__init__(master, bg=FONDO)
        self.al_comenzar = al_comenzar

        contenido = tk.Frame(self, bg=FONDO)
        contenido.place(relx=0.5, rely=0.48, anchor="center")

        tk.Label(
            contenido,
            text="✦",
            font=("Segoe UI", 46),
            fg=ROSA,
            bg=FONDO,
        ).pack(pady=(0, 8))

        tk.Label(
            contenido,
            text="Un corazón de estrellas",
            font=("Segoe UI", 30, "bold"),
            fg=TEXTO,
            bg=FONDO,
        ).pack()

        tk.Label(
            contenido,
            text="Mira cómo cientos de estrellas se unen para formar un corazón.",
            font=("Segoe UI", 12),
            fg=SECUNDARIO,
            bg=FONDO,
            wraplength=500,
            justify="center",
        ).pack(pady=(12, 30))

        tk.Button(
            contenido,
            text="Comenzar",
            command=self.al_comenzar,
            font=("Segoe UI", 12, "bold"),
            fg="white",
            bg="#d93458",
            activeforeground="white",
            activebackground="#ed4569",
            relief="flat",
            cursor="hand2",
            padx=30,
            pady=12,
            bd=0,
        ).pack()

        tk.Label(
            self,
            text="Una pequeña animación hecha con Python",
            font=("Segoe UI", 9),
            fg="#6f6872",
            bg=FONDO,
        ).pack(side="bottom", pady=20)
