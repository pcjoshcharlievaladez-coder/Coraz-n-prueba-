import tkinter as tk

from pantalla_inicial import PantallaInicial

class Aplicacion:
    def __init__(self, root):
        self.root = root
        self.root.title("Corazón de estrellas")
        self.root.geometry("900x700")
        self.root.minsize(720, 560)
        self.root.configure(bg="#09090f")
        self.pantalla_actual = None
        self.mostrar_inicio()

    def mostrar_inicio(self):
        self._cambiar_pantalla(
            PantallaInicial(self.root, self.mostrar_interfaz)
        )

    def mostrar_interfaz(self):
        from interfaz import Interfaz

        self._cambiar_pantalla(
            Interfaz(self.root, self.mostrar_inicio)
        )

    def _cambiar_pantalla(self, pantalla):
        if self.pantalla_actual is not None:
            detener = getattr(self.pantalla_actual, "detener", None)
            if detener is not None:
                detener()
            self.pantalla_actual.destroy()

        self.pantalla_actual = pantalla
        pantalla.pack(fill="both", expand=True)


def main():
    root = tk.Tk()
    Aplicacion(root)
    root.mainloop()


if __name__ == "__main__":
    main()
