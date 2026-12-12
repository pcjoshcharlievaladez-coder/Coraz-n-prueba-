import turtle
import math
import random
import time

# --- La ventana ---
pantalla = turtle.Screen()
pantalla.setup(700, 700)
pantalla.bgcolor("black")
pantalla.title("Corazon de estrellas")
pantalla.tracer(0)          # dibujamos todo de golpe

COLORES = ["#d12709", "#ff4800", "#fc0000",
           "#ff4b03", "#c44b2d"]

# --- Crear las estrellas ---
estrellas = []
for i in range(800):
    t = random.uniform(0, 2 * math.pi)
    # La formula matematica del corazon:
    hx = 16 * math.sin(t) ** 3
    hy = (13 * math.cos(t) - 5 * math.cos(2 * t)
          - 2 * math.cos(3 * t) - math.cos(4 * t))
    # Unas van al borde y otras rellenan adentro
    if random.random() < 0.55:
        escala = 1.0
    else:
        escala = math.sqrt(random.random()) * 0.92
    estrellas.append({
        "corazon": (hx * 15 * escala, hy * 15 * escala),
        "dispersa": (random.uniform(-320, 320),
                     random.uniform(-320, 320)),
        "color": random.choice(COLORES),
        "tamano": random.randint(2, 5),
    })

pantalla.update()
canvas = pantalla.getcanvas()
ancho = canvas.winfo_width()
alto = canvas.winfo_height()
centro_x = canvas.canvasx(ancho / 2)
centro_y = canvas.canvasy(alto / 2)
for e in estrellas:
    e["item"] = canvas.create_oval(
        0, 0, 0, 0, fill=e["color"], outline=e["color"])

# --- La animacion ---
estado = {"fase": "juntar", "inicio": time.perf_counter()}
DURACION = {"juntar": 10.5, "quedarse": 5.2,
            "dispersar": 0.9, "esperar": 0.9}
INTERVALO_MS = 16

def suavizar(p):
    return p * p * p * (p * (p * 6 - 15) + 10)

def animar():
    fase = estado["fase"]
    p = min((time.perf_counter() - estado["inicio"]) / DURACION[fase], 1)

    if p >= 1:
        orden = ["juntar", "quedarse",
                 "dispersar", "esperar"]
        siguiente = orden[(orden.index(fase) + 1) % 4]
        estado["fase"] = siguiente
        estado["inicio"] = time.perf_counter()
        if siguiente == "dispersar":
            for e in estrellas:
                e["dispersa"] = (
                    random.uniform(-320, 320),
                    random.uniform(-320, 320))
        fase = siguiente
        p = 0

    if fase == "juntar":
        formado = suavizar(p)
    elif fase == "quedarse":
        formado = 1
    elif fase == "dispersar":
        formado = 1 - suavizar(p)
    else:
        formado = 0

    latido = 1 + 0.03 * math.sin(time.perf_counter() * 3)

    for e in estrellas:
        dx, dy = e["dispersa"]
        cx, cy = e["corazon"]
        x = dx + (cx * latido - dx) * formado
        y = dy + (cy * latido - dy) * formado
        radio = e["tamano"] / 2
        x_canvas = centro_x + x
        y_canvas = centro_y - y
        canvas.coords(
            e["item"],
            x_canvas - radio, y_canvas - radio,
            x_canvas + radio, y_canvas + radio)

    pantalla.update()
    pantalla.ontimer(animar, INTERVALO_MS)

animar()
pantalla.mainloop()