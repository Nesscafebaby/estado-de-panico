#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LOS SOPRANO: ESTADO DE PÁNICO
Aventura narrativa interactiva con interfaz gráfica (Tkinter).

Requisitos: Python 3.10 o superior (usa match-case). No necesita librerías externas.

Uso:
    python juego.py                  -> jugar con interfaz gráfica
    python juego.py --verificar      -> cuenta decisiones, valida el mapa y exporta diagrama_completo.mmd
    python juego.py --simular 500    -> simula 500 partidas al azar (prueba de estabilidad)

Organización del código:
    1. Constantes y datos          5. Verificación y simulación (modo consola)
    2. Lectura del guion           6. Arte: escenas y retratos dibujados con Canvas
    3. Reglas (condiciones/efectos) 7. Interfaz gráfica (clase Juego)
    4. Motor de la historia        8. Programa principal
"""

import math
import random
import re
import sys
from collections import defaultdict

try:
    import tkinter as tk
    from tkinter import messagebox, simpledialog
except ImportError:          # permite usar --verificar aunque no haya Tkinter
    tk = None

from historia import TEXTO_HISTORIA
from sonido import Audio

# ============================================================================
# 1. CONSTANTES Y DATOS
# ============================================================================
ALIAS = {"d": "dinero", "r": "respeto", "f": "familia", "m": "mente", "c": "fbi"}
INICIO = {"dinero": 50, "respeto": 50, "familia": 50, "mente": 50, "fbi": 10}
ETIQUETAS = {"dinero": "DINERO", "respeto": "RESPETO", "familia": "FAMILIA",
             "mente": "PAZ MENTAL", "fbi": "CALOR FBI"}
COLORES = {"dinero": "#4caf50", "respeto": "#d4a017", "familia": "#4a90d9",
           "mente": "#a070d0", "fbi": "#d94a4a"}
CAPITULOS = {
    "p": ("PRÓLOGO", "Un día cualquiera en North Caldwell"),
    "t1": ("TEMPORADA 1", "La terapia y la conspiración"),
    "t2": ("TEMPORADA 2", "El pez que habla"),
    "t3": ("TEMPORADA 3", "Ralph y los silencios de Carmela"),
    "t4": ("TEMPORADA 4", "La casa dividida"),
    "t5": ("TEMPORADA 5", "Sangre de tu sangre"),
    "t6": ("TEMPORADA 6", "Después del disparo"),
    "e": ("EPÍLOGO", "La cena"),
    "f": ("FINAL", ""),
}
DESGASTE_RESPETO = 8      # el respeto se desgasta al avanzar de capítulo
FINALES_GLOBALES = ("fin_prision", "fin_abandono", "fin_traicion", "fin_colapso")
ESCENAS_VALIDAS = ("ciudad", "casa", "jardin", "consultorio", "bing", "restaurante", "carro",
                   "bosque", "hospital", "carcel", "carniceria", "puerto", "negro")


def capitulo_de(nid):
    """Devuelve la clave de capítulo a partir del identificador de un nodo."""
    if nid.startswith("fin"):
        return "f"
    if re.match(r"t\d", nid):
        return nid[:2]
    if nid.startswith(("intro", "pa")):
        return "p"
    return "e"


# ============================================================================
# 2. LECTURA DEL GUION
# ============================================================================
def cargar_historia(texto):
    """Convierte el guion en un diccionario {id: nodo}. Ver formato en historia_a.py."""
    nodos, actual = {}, None
    bg, quien = "ciudad", "-"
    for linea in texto.splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("//"):
            continue
        if linea.startswith("@"):
            partes = linea[1:].split()
            actual = {"id": partes[0], "tipo": "decision", "bg": bg, "who": quien,
                      "texto": "", "titulo": "", "opciones": [], "reglas": []}
            for p in partes[1:]:
                if p.startswith("!"):
                    actual["tipo"] = p[1:]
                elif p.startswith("bg:"):
                    bg = actual["bg"] = p[3:]
                elif p.startswith("who:"):
                    quien = actual["who"] = p[4:]
            nodos[actual["id"]] = actual
        elif linea.startswith(">"):
            izquierda, derecha = linea[1:].split(" -> ")
            campos = [x.strip() for x in derecha.split("|")] + ["", ""]
            actual["opciones"].append({"texto": izquierda.strip(), "destino": campos[0],
                                       "efectos": campos[1], "req": campos[2]})
        elif linea.startswith("?"):
            req, destino = linea[1:].split(" -> ")
            actual["reglas"].append((req.strip(), destino.strip()))
        elif linea.startswith("#") and actual["tipo"] == "fin":
            actual["titulo"] = linea[1:].strip()
        else:
            actual["texto"] += (" " if actual["texto"] else "") + linea
    return nodos


# ============================================================================
# 3. REGLAS: ESTADO, CONDICIONES Y EFECTOS
# ============================================================================
class Estado:
    """Variables de estado de la partida: medidores, banderas (decisiones previas) y ruta."""

    def __init__(self, apodo):
        self.apodo = apodo
        self.stats = dict(INICIO)      # medidores numéricos 0-100
        self.flags = set()             # decisiones y sucesos recordados
        self.ruta = []                 # ids de nodos visitados
        self.decisiones = 0


def cumple(req, estado):
    """Evalúa un requisito como 'r>=60 & !orgullo & confia_melfi'."""
    if not req or req.strip() == "else":
        return True
    for termino in req.split("&"):
        termino = termino.strip()
        m = re.fullmatch(r"([a-z]+)(>=|<=|==|>|<)(\d+)", termino)
        if m and m.group(1) in ALIAS:
            valor = estado.stats[ALIAS[m.group(1)]]
            limite = int(m.group(3))
            match m.group(2):                       # selección múltiple
                case ">=":
                    ok = valor >= limite
                case "<=":
                    ok = valor <= limite
                case ">":
                    ok = valor > limite
                case "<":
                    ok = valor < limite
                case _:
                    ok = valor == limite
        else:
            negado = termino.startswith("!")
            ok = (termino.lstrip("!") in estado.flags) != negado
        if not ok:
            return False
    return True


def aplicar_efectos(estado, efectos):
    """Aplica 'r+3 m-2 +bandera -otra' sobre el estado, limitando medidores a 0-100."""
    for token in efectos.split():
        m = re.fullmatch(r"([a-z])([+-])(\d+)", token)
        if m and m.group(1) in ALIAS:
            clave = ALIAS[m.group(1)]
            delta = int(m.group(3)) * (1 if m.group(2) == "+" else -1)
            estado.stats[clave] = max(0, min(100, estado.stats[clave] + delta))
        elif token.startswith("+"):
            estado.flags.add(token[1:])
        elif token.startswith("-"):
            estado.flags.discard(token[1:])


def render_texto(texto, estado):
    """Resuelve [[bandera:texto]], [[!bandera:texto]] y {apodo}."""
    def reemplazo(m):
        negado, bandera, contenido = m.groups()
        return contenido if (bandera in estado.flags) != bool(negado) else ""
    texto = re.sub(r"\[\[(!?)(\w+):(.*?)\]\]", reemplazo, texto)
    return texto.replace("{apodo}", estado.apodo)


# ============================================================================
# 4. MOTOR DE LA HISTORIA
# ============================================================================
class Motor:
    """Lógica del juego sin interfaz: navega nodos, aplica efectos y detecta derrotas."""

    def __init__(self, nodos, apodo):
        self.nodos = nodos
        self.estado = Estado(apodo)
        self.actual = None
        self.cap = None            # capítulo actual (para el desgaste del respeto)

    def derrota_global(self):
        """Finales automáticos cuando un medidor llega a su límite."""
        s = self.estado.stats
        if s["fbi"] >= 100:
            return "fin_prision"
        if s["familia"] <= 0:
            return "fin_abandono"
        if s["respeto"] <= 0:
            return "fin_traicion"
        if s["mente"] <= 0:
            return "fin_colapso"
        return None

    def resolver(self, destino):
        """Entra a un nodo; atraviesa nodos automáticos (!check) con if / elif / else."""
        cap = capitulo_de(destino)
        if cap != self.cap and cap != "f":
            if self.cap is not None:       # el respeto se desgasta cada vez que pasa el tiempo
                s = self.estado.stats
                s["respeto"] = max(0, s["respeto"] - DESGASTE_RESPETO)
            self.cap = cap
        while True:
            fallo = self.derrota_global()
            if fallo and not destino.startswith("fin_"):
                destino = fallo
            nodo = self.nodos[destino]
            if nodo["tipo"] != "check":
                break
            for req, siguiente in nodo["reglas"]:
                if cumple(req, self.estado):
                    destino = siguiente
                    break
        self.actual = nodo
        self.estado.ruta.append(destino)
        return nodo

    def opciones_visibles(self, nodo):
        return [o for o in nodo["opciones"] if cumple(o["req"], self.estado)]

    def elegir(self, opcion):
        """Aplica los efectos de la opción elegida y avanza al siguiente nodo."""
        if len(self.opciones_visibles(self.actual)) >= 2:
            self.estado.decisiones += 1
        aplicar_efectos(self.estado, opcion["efectos"])
        return self.resolver(opcion["destino"])


# ============================================================================
# 5. VERIFICACIÓN Y SIMULACIÓN (MODO CONSOLA)
# ============================================================================
def verificar(nodos):
    """Cuenta decisiones y valida enlaces, alcanzabilidad y reglas del proyecto."""
    errores = []
    decisiones = [n for n in nodos.values() if n["tipo"] == "decision" and len(n["opciones"]) >= 2]
    for n in nodos.values():
        destinos = [o["destino"] for o in n["opciones"]] + [d for _, d in n["reglas"]]
        for d in destinos:
            if d not in nodos:
                errores.append(f"'{n['id']}' apunta a '{d}', que no existe")
        if n["bg"] not in ESCENAS_VALIDAS:
            errores.append(f"'{n['id']}' usa escena desconocida '{n['bg']}'")
        if n["tipo"] == "decision" and not n["opciones"]:
            errores.append(f"'{n['id']}' no tiene opciones")
        if n["tipo"] == "decision" and len(n["opciones"]) >= 2:
            if sum(1 for o in n["opciones"] if not o["req"]) < 2:
                errores.append(f"'{n['id']}' tiene menos de 2 opciones sin requisito")
        if n["tipo"] == "check" and (not n["reglas"] or n["reglas"][-1][0] != "else"):
            errores.append(f"'{n['id']}' (check) debe terminar con '? else'")
    visto, pila = set(FINALES_GLOBALES) | {"intro"}, ["intro"]
    while pila:
        nid = pila.pop()
        n = nodos[nid]
        for d in [o["destino"] for o in n["opciones"]] + [d for _, d in n["reglas"]]:
            if d in nodos and d not in visto:
                visto.add(d)
                pila.append(d)
    for nid in sorted(set(nodos) - visto):
        errores.append(f"'{nid}' es inalcanzable")
    por_cap = defaultdict(int)
    for n in decisiones:
        por_cap[capitulo_de(n["id"])] += 1
    finales = [n for n in nodos.values() if n["tipo"] == "fin"]
    print("=" * 60)
    print("VERIFICACIÓN DEL MAPA DE LA HISTORIA")
    print("=" * 60)
    for clave, (titulo, _) in CAPITULOS.items():
        if por_cap[clave]:
            print(f"  {titulo:<14} {por_cap[clave]:>3} decisiones")
    print(f"  {'TOTAL':<14} {len(decisiones):>3} decisiones (mínimo en equipo: 300 | individual: 200)")
    print(f"  Nodos totales: {len(nodos)}  |  Finales distintos: {len(finales)}")
    print(f"  Opciones condicionadas por estado: {sum(1 for n in nodos.values() for o in n['opciones'] if o['req'])}")
    print(f"  Cumple mínimo de 300 decisiones: {'SÍ' if len(decisiones) >= 300 else 'NO'}")
    print("-" * 60)
    print("ERRORES:" if errores else "Sin errores de enlaces ni de reglas.")
    for e in errores:
        print("  -", e)
    exportar_diagrama(nodos)
    return 1 if errores else 0


def exportar_diagrama(nodos, archivo="diagrama_completo.mmd"):
    """Genera un diagrama Mermaid con TODAS las decisiones, rutas y finales."""
    lineas = ["graph TD"]
    for n in nodos.values():
        for o in n["opciones"]:
            lineas.append(f"  {n['id']} --> {o['destino']}")
        for _, d in n["reglas"]:
            lineas.append(f"  {n['id']} -.-> {d}")
    for n in nodos.values():
        if n["tipo"] == "fin":
            lineas.append(f"  style {n['id']} fill:#7a1f1f,color:#fff")
    with open(archivo, "w", encoding="utf-8") as f:
        f.write("\n".join(lineas) + "\n")
    print(f"Diagrama completo exportado en: {archivo}")


def simular(nodos, partidas):
    """Juega partidas al azar para comprobar que no hay callejones sin salida."""
    finales, longitudes = defaultdict(int), []
    for _ in range(partidas):
        motor = Motor(nodos, "Bot")
        nodo = motor.resolver("intro")
        pasos = 0
        while nodo["tipo"] != "fin":
            nodo = motor.elegir(random.choice(motor.opciones_visibles(nodo)))
            pasos += 1
            if pasos > 5000:
                raise RuntimeError("Posible ciclo infinito en la historia")
        finales[nodo["id"]] += 1
        longitudes.append(motor.estado.decisiones)
    print(f"Partidas simuladas: {partidas} | Decisiones por partida: "
          f"min {min(longitudes)}, promedio {sum(longitudes) / len(longitudes):.0f}, max {max(longitudes)}")
    for fin, cuantas in sorted(finales.items(), key=lambda x: -x[1]):
        print(f"  {fin:<14} {cuantas:>5}  ({100 * cuantas / partidas:.1f}%)")


# ============================================================================
# 6. ARTE: ESCENAS Y RETRATOS (todo dibujado con formas de Canvas)
# ============================================================================
W, H = 1000, 330


def _t(tag):
    return ("esc",) + ((tag,) if tag else ())


def rect(c, x1, y1, x2, y2, fill, tag="", **kw):
    return c.create_rectangle(x1, y1, x2, y2, fill=fill, outline=kw.pop("outline", ""), tags=_t(tag), **kw)


def ovalo(c, x1, y1, x2, y2, fill, tag="", **kw):
    return c.create_oval(x1, y1, x2, y2, fill=fill, outline=kw.pop("outline", ""), tags=_t(tag), **kw)


def poli(c, pts, fill, tag="", **kw):
    return c.create_polygon(pts, fill=fill, outline=kw.pop("outline", ""), tags=_t(tag), **kw)


def rotulo(c, x, y, s, fill, size=14, tag=""):
    return c.create_text(x, y, text=s, fill=fill, font=("Georgia", size, "bold"), tags=_t(tag))


def mezcla(a, b, t):
    ca = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    cb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(ca[k] + (cb[k] - ca[k]) * t) for k in range(3))


def degradado(c, y1, y2, a, b, pasos=16):
    alto = (y2 - y1) / pasos
    for i in range(pasos):
        rect(c, 0, y1 + i * alto, W, y1 + (i + 1) * alto + 1, mezcla(a, b, i / (pasos - 1)))


def esc_ciudad(c, an):
    degradado(c, 0, H, "#080e20", "#543043", pasos=32)
    for radio, color in ((64, "#26223a"), (48, "#383048"), (35, "#504157")):
        ovalo(c, 883 - radio, 67 - radio, 883 + radio, 67 + radio, color)
    az = random.Random(7)
    for _ in range(45):
        x, y = az.randint(0, W), az.randint(0, 150)
        an["estrella"].append(ovalo(c, x, y, x + 2, y + 2, "#ffffff"))
    ovalo(c, 860, 44, 906, 90, "#f3dec4")
    fondo = random.Random(23)
    for x in range(0, W, 27):
        alto = fondo.randint(24, 108)
        rect(c, x, 286 - alto, x + fondo.randint(19, 37), 289, "#232037")
    x = 0
    while x < W:
        ancho, alto = az.randint(45, 95), az.randint(80, 200)
        rect(c, x, H - 40 - alto, x + ancho, H - 40, "#0c0c18")
        for wy in range(H - 30 - alto, H - 55, 22):
            for wx in range(x + 8, x + ancho - 10, 16):
                if az.random() < 0.35:
                    rect(c, wx, wy, wx + 7, wy + 10, "#e8c860")
        x += ancho + 4
    degradado(c, H - 40, H, "#242638", "#0c101e", pasos=8)
    reflejos = random.Random(14)
    for _ in range(36):
        x, y = reflejos.randrange(W), reflejos.randrange(292, H)
        ancho = reflejos.randint(4, 30)
        rect(c, x, y, x + ancho, y + 1, reflejos.choice(("#513441", "#33415c", "#6b524c")))


def esc_casa(c, an):
    degradado(c, 0, 250, "#3b2a22", "#2a1c18")
    rect(c, 0, 250, W, H, "#1c120d")
    rect(c, 70, 40, 270, 180, "#0e1630", outline="#8a6a50", width=6)
    rect(c, 166, 40, 174, 180, "#8a6a50")
    rect(c, 70, 106, 270, 114, "#8a6a50")
    ovalo(c, 200, 55, 230, 85, "#f2efd8")
    rect(c, 330, 150, 660, 205, "#6e3434")
    rect(c, 310, 190, 680, 265, "#5a2a2a")
    rect(c, 300, 180, 345, 270, "#4a2020")
    rect(c, 650, 180, 695, 270, "#4a2020")
    ovalo(c, 690, 20, 800, 130, "#ffd870", stipple="gray25")
    rect(c, 740, 70, 748, 250, "#2a2a2a")
    poli(c, [715, 70, 775, 70, 762, 25, 728, 25], "#e8c860")
    rect(c, 430, 45, 560, 125, "#1a1210", outline="#8a6a50", width=4)
    rect(c, 442, 57, 548, 113, "#6a5a40")


def esc_jardin(c, an):
    degradado(c, 0, 250, "#f2a65a", "#5f86b8")
    poli(c, [560, 130, 760, 60, 960, 130], "#2a211d")
    rect(c, 580, 130, 940, 260, "#3a2d27")
    for x in (610, 700, 800, 880):
        rect(c, x, 160, x + 40, 205, "#f3d27a")
    rect(c, 0, 250, W, H, "#1f3d24")
    ovalo(c, 40, 235, 540, 325, "#2f7fb8")
    ovalo(c, 70, 247, 510, 312, "#4aa3d8")
    for x in (180, 300, 410):          # los patos (se animan)
        ovalo(c, x, 268, x + 46, 290, "#8a6a42", "pato")
        ovalo(c, x + 30, 254, x + 52, 274, "#1f7a3a", "pato")
        poli(c, [x + 50, 262, x + 62, 266, x + 50, 270], "#e8a020", "pato")


def esc_consultorio(c, an):
    degradado(c, 0, 255, "#24342c", "#1a2620")
    rect(c, 0, 255, W, H, "#3a2a1e")
    rect(c, 40, 30, 330, 230, "#2a1c12")
    colores = ["#7a2a2a", "#2a5a7a", "#6a6a2a", "#4a2a6a", "#2a6a4a"]
    for fila in range(3):
        rect(c, 40, 80 + fila * 60, 330, 86 + fila * 60, "#4a3322")
        for i in range(14):
            rect(c, 50 + i * 20, 45 + fila * 60, 64 + i * 20, 80 + fila * 60, colores[(i + fila) % 5])
    rect(c, 390, 130, 710, 190, "#7a4528")
    rect(c, 400, 170, 700, 262, "#6a3a22")
    rect(c, 410, 180, 540, 240, "#7e4a2c")
    rect(c, 560, 180, 690, 240, "#7e4a2c")
    rect(c, 740, 140, 748, 255, "#2a2a2a")
    poli(c, [715, 140, 775, 140, 762, 100, 728, 100], "#e8d9a0")
    ovalo(c, 700, 90, 790, 190, "#ffd870", stipple="gray25")
    rect(c, 360, 40, 430, 100, "#1a1210", outline="#8a6a50", width=3)
    rect(c, 520, 40, 620, 100, "#1a1210", outline="#8a6a50", width=3)
    ovalo(c, 40, 240, 90, 270, "#6a3a22")
    for dx, dy in ((-18, -34), (6, -44), (24, -30)):
        ovalo(c, 60 + dx, 235 + dy, 80 + dx, 255 + dy, "#2a7a3a")


def esc_bing(c, an):
    degradado(c, 0, H, "#1a0508", "#3a0a14")
    rect(c, 200, 235, 800, 262, "#4a1020")
    rect(c, 496, 60, 504, 238, "#c8c8d0")
    for x0, col in ((120, "#ff4fa0"), (380, "#4fa0ff"), (640, "#ffd84f")):
        poli(c, [x0, 0, x0 + 60, 0, x0 + 140, 230, x0 - 20, 230], col, stipple="gray12")
    an["neon"].append(rotulo(c, 500, 36, "BADA BING", "#ff4fa0", 26))
    rect(c, 0, 205, 180, H, "#2a0a10")
    for i in range(5):
        rect(c, 12 + i * 30, 170, 28 + i * 30, 205, ("#2a7a3a", "#7a4a1a", "#7a1a1a")[i % 3])
    for x in (240, 740):
        ovalo(c, x, 275, x + 90, 305, "#3a1218")


def esc_restaurante(c, an):
    degradado(c, 0, 250, "#2a1b14", "#3a251a")
    rect(c, 0, 150, W, 250, "#4a2c1c")
    rect(c, 0, 250, W, H, "#1c120d")
    rect(c, 70, 160, 400, 262, "#7a1f24")
    rect(c, 60, 140, 410, 175, "#8e2a30")
    rect(c, 150, 214, 320, 224, "#3a2416")
    rect(c, 230, 224, 240, 275, "#3a2416")
    ovalo(c, 225, 200, 245, 214, "#ffd870")
    rect(c, 500, 40, 700, 150, "#0e1630", outline="#8a6a50", width=5)
    an["neon"].append(rotulo(c, 600, 95, "OPEN", "#4fc8ff", 22))
    for x in (150, 330, 560):
        rect(c, x, 0, x + 3, 40, "#2a2a2a")
        ovalo(c, x - 22, 38, x + 25, 68, "#ffd870")
    ovalo(c, 560, 200, 760, 250, "#e8d9a0", stipple="gray25")


def esc_carro(c, an):
    degradado(c, 0, 150, "#0b1022", "#2a2a48")
    rect(c, 0, 150, W, 260, "#14141c")
    poli(c, [470, 150, 530, 150, 900, 262, 100, 262], "#22222a")
    for x in (40, 150, 800, 900):
        poli(c, [x, 150, x + 18, 80, x + 36, 150], "#0c1a14")
    for _ in range(6):
        an["raya"].append([rect(c, 495, 150, 505, 155, "#e8e0a0"), random.random()])
    rect(c, 0, 258, W, H, "#0e0e12")
    c.create_oval(330, 235, 670, 440, outline="#1a1a20", width=16, tags=_t(""))
    rect(c, 470, 8, 530, 30, "#1a1a20")


def esc_bosque(c, an):
    degradado(c, 0, H, "#0a1a14", "#17312a")
    ovalo(c, 150, 30, 200, 80, "#e8efe0")
    az = random.Random(3)
    for i in range(16):
        x = i * 64 + az.randint(-10, 10)
        base = 250 + az.randint(0, 40)
        for k in range(3):
            poli(c, [x - 40 + k * 6, base - k * 50, x + 20, base - 70 - k * 50, x + 80 - k * 6, base - k * 50],
                 mezcla("#0a2418", "#143a28", az.random()))
    rect(c, 0, 270, W, H, "#0a140e")
    for _ in range(6):
        ovalo(c, az.randint(0, 900), az.randint(200, 290), az.randint(900, 1000), az.randint(290, 320),
              "#c8d8d0", stipple="gray12")


def esc_hospital(c, an):
    degradado(c, 0, 255, "#c8dede", "#a8c4c4")
    rect(c, 0, 255, W, H, "#7a9a9a")
    rect(c, 80, 190, 560, 245, "#e8eef0")
    rect(c, 80, 160, 190, 200, "#ffffff")
    rect(c, 70, 245, 90, 290, "#555a60")
    rect(c, 550, 245, 570, 290, "#555a60")
    rect(c, 640, 70, 900, 200, "#0a0f0a", outline="#444", width=5)
    an["latido"].append((c.create_line(650, 140, 890, 140, fill="#44ff88", width=2, tags=_t("")), 650, 140, 240))
    rect(c, 600, 60, 606, 260, "#999999")
    ovalo(c, 590, 40, 620, 90, "#aee0f0")
    for y in range(40, 160, 22):
        rect(c, 300, y, 480, y + 10, "#e8f0f0")


def esc_carcel(c, an):
    degradado(c, 0, H, "#3a3d42", "#25272b")
    rect(c, 560, 50, 780, 150, "#1a2a3a", outline="#15161a", width=6)
    for x in range(20, W, 70):
        rect(c, x, 0, x + 12, H, "#15161a")
    rect(c, 0, 80, W, 90, "#15161a")
    rect(c, 80, 235, 360, 262, "#5a5a60")
    rect(c, 80, 195, 360, 215, "#4a4a50")
    ovalo(c, 480, -20, 520, 20, "#ffe8a0")


def esc_carniceria(c, an):
    degradado(c, 0, 230, "#d8d2c4", "#b8b2a4")
    for x in range(0, W, 50):
        rect(c, x, 0, x + 1, 230, "#9a948a")
    for y in range(0, 230, 50):
        rect(c, 0, y, W, y + 1, "#9a948a")
    rect(c, 300, 20, 700, 80, "#8a1c1c", outline="#e8d9a0", width=3)
    rotulo(c, 500, 50, "SATRIALE'S", "#f4ead0", 24)
    rect(c, 0, 230, W, H, "#7a1f1f")
    rect(c, 0, 225, W, 250, "#c8c2b4")
    for x in (80, 170, 260, 600, 690):
        rect(c, x, 95, x + 3, 130, "#444444")
        ovalo(c, x - 8, 125, x + 12, 190, "#a8453a")
    an["neon"].append(rotulo(c, 140, 270, "ABIERTO", "#ff6a4f", 16))


def esc_puerto(c, an):
    degradado(c, 0, 220, "#05070f", "#1d2438")
    rect(c, 0, 220, W, H, "#0b1a2c")
    for y in range(230, H, 12):
        rect(c, 0, y, W, y + 2, "#12304a")
    for x, col in ((40, "#7a2a2a"), (200, "#2a5a7a"), (360, "#7a6a2a"), (520, "#2a5a7a")):
        rect(c, x, 150, x + 140, 225, col)
        sombra = mezcla(col, "#000000", 1 / 3)
        for k in range(1, 6):
            rect(c, x + k * 23, 150, x + k * 23 + 2, 225, sombra)
    rect(c, 700, 40, 712, 225, "#444a55")
    rect(c, 640, 40, 860, 52, "#444a55")
    for x in (80, 460, 940):
        rect(c, x, 70, x + 4, 225, "#222")
        ovalo(c, x - 14, 60, x + 18, 84, "#ffe8a0", stipple="gray50")
    ovalo(c, 860, 30, 900, 70, "#e8e8d8")


def esc_negro(c, an):
    rect(c, 0, 0, W, H, "#000000")


ESCENAS = {"ciudad": esc_ciudad, "casa": esc_casa, "jardin": esc_jardin, "consultorio": esc_consultorio,
           "bing": esc_bing, "restaurante": esc_restaurante, "carro": esc_carro, "bosque": esc_bosque,
           "hospital": esc_hospital, "carcel": esc_carcel, "carniceria": esc_carniceria,
           "puerto": esc_puerto, "negro": esc_negro}

# nombre, piel, pelo, traje, rasgos
PERSONAJES = {
    "tony": ("Tony Soprano", "#dcaa86", "#2a211d", "#1b1e2e", "corto grande"),
    "carmela": ("Carmela Soprano", "#e8bd9a", "#4a2c1f", "#7a2a3a", "largo mujer"),
    "meadow": ("Meadow Soprano", "#e8bd9a", "#3b2a22", "#2f4a6a", "largo mujer"),
    "aj": ("A.J. Soprano", "#e0b48f", "#2a2018", "#3a3a3a", "corto"),
    "livia": ("Livia Soprano", "#e3bfa5", "#b8b8b8", "#4a3a5a", "corto mujer gafas"),
    "junior": ("Tío Junior", "#d9a98a", "#9a9a9a", "#2a2a35", "calvo gafas grande"),
    "chris": ("Christopher Moltisanti", "#e0b08c", "#16120f", "#222a3a", "corto"),
    "paulie": ("Paulie Gualtieri", "#dbb08e", "#8d8d8d", "#2b3a2b", "corto"),
    "silvio": ("Silvio Dante", "#d9a98a", "#1a1a1a", "#1a2230", "corto"),
    "pussy": ("Big Pussy", "#d6a284", "#2a2a2a", "#3a2a22", "calvo bigote grande"),
    "melfi": ("Dra. Jennifer Melfi", "#ecc8aa", "#c9a46a", "#3d4a6b", "largo mujer"),
    "ralph": ("Ralph Cifaretto", "#dcae8c", "#2a2018", "#5a2a2a", "calvo bigote"),
    "tonyb": ("Tony Blundetto", "#dcaa86", "#1d1814", "#33383f", "corto"),
    "phil": ("Phil Leotardo", "#d6a688", "#8a8a8a", "#222222", "calvo gafas grande"),
    "agente": ("Agente federal", "#e0b898", "#2a2a2a", "#3c4452", "corto gafas"),
    "richie": ("Richie Aprile", "#d9a98a", "#2a2018", "#2a2a2a", "corto bigote"),
    "janice": ("Janice Soprano", "#e8bd9a", "#3a2a22", "#6a4a7a", "largo mujer"),
    "adriana": ("Adriana La Cerva", "#e8bd9a", "#1d1410", "#5a1f2a", "largo mujer"),
    "furio": ("Furio Giunta", "#d6a688", "#1a1a1a", "#2d2d2d", "corto"),
}


def dibujar_retrato(c, quien):
    """Dibuja un busto estilizado del personaje que habla, en el lado derecho de la escena."""
    if quien not in PERSONAJES:
        return
    nombre, piel, pelo, traje, rasgos = PERSONAJES[quien]
    cx, base = 850, H
    k = 1.12 if "grande" in rasgos else 1.0
    cy = base - 190
    rx, ry = 48 * k, 58 * k
    mujer = "mujer" in rasgos

    def ov(x1, y1, x2, y2, fill, **kw):
        c.create_oval(x1, y1, x2, y2, fill=fill, outline=kw.get("outline", ""), width=kw.get("width", 1), tags="ret")

    if "largo" in rasgos:                                     # cabello largo detrás
        ov(cx - rx - 12, cy - ry - 10, cx + rx + 12, cy + ry + 80, pelo)
    c.create_polygon(cx - 125, base, cx - 105, base - 85, cx - 45, base - 108, cx + 45, base - 108,
                     cx + 105, base - 85, cx + 125, base, fill=traje, outline="", tags="ret")
    c.create_rectangle(cx - 16, cy + ry - 12, cx + 16, base - 100, fill=piel, outline="", tags="ret")
    if mujer:
        c.create_polygon(cx - 30, base - 108, cx + 30, base - 108, cx, base - 62, fill=piel, outline="", tags="ret")
    else:
        c.create_polygon(cx - 30, base - 108, cx + 30, base - 108, cx, base - 50, fill="#f0f0f0", outline="", tags="ret")
        c.create_polygon(cx - 7, base - 100, cx + 7, base - 100, cx + 10, base - 60, cx, base - 52, cx - 10, base - 60,
                         fill="#8a1c1c", outline="", tags="ret")
    ov(cx - rx - 6, cy - 10, cx - rx + 8, cy + 16, piel)      # orejas
    ov(cx + rx - 8, cy - 10, cx + rx + 6, cy + 16, piel)
    ov(cx - rx, cy - ry, cx + rx, cy + ry, piel)              # cabeza
    if "calvo" in rasgos:
        ov(cx - rx - 2, cy - 18, cx - rx + 16, cy + 22, pelo)
        ov(cx + rx - 16, cy - 18, cx + rx + 2, cy + 22, pelo)
    else:
        c.create_arc(cx - rx - 3, cy - ry - 8, cx + rx + 3, cy + ry * 0.35, start=0, extent=180,
                     fill=pelo, outline="", style="chord", tags="ret")
    for sx in (-1, 1):                                        # ojos y cejas
        ov(cx + sx * 19 - 5, cy - 9, cx + sx * 19 + 5, cy - 2, "#111111")
        c.create_line(cx + sx * 19 - 9, cy - 16, cx + sx * 19 + 9, cy - 18 + sx * 2, fill=pelo if "calvo" not in rasgos else "#444",
                      width=3, tags="ret")
    c.create_line(cx, cy - 2, cx - 4, cy + 16, cx + 3, cy + 17, fill="#9a6a50", width=2, tags="ret")
    c.create_line(cx - 14, cy + 32, cx, cy + 36, cx + 14, cy + 32, smooth=True, fill="#5a2a2a", width=3, tags="ret")
    if "gafas" in rasgos:
        for sx in (-1, 1):
            ov(cx + sx * 19 - 13, cy - 19, cx + sx * 19 + 13, cy + 8, "", outline="#222222", width=2)
        c.create_line(cx - 6, cy - 8, cx + 6, cy - 8, fill="#222222", width=2, tags="ret")
    if "bigote" in rasgos:
        c.create_polygon(cx - 17, cy + 21, cx, cy + 17, cx + 17, cy + 21, cx + 13, cy + 28, cx, cy + 23, cx - 13, cy + 28,
                         fill=pelo, outline="", tags="ret")
    c.create_rectangle(cx - 112, base - 24, cx + 112, base - 3, fill="#000000", outline="#a8842c", tags="ret")
    c.create_text(cx, base - 13, text=nombre, fill="#e8c860", font=("Georgia", 11, "bold"), tags="ret")


# ============================================================================
# 7. INTERFAZ GRÁFICA
# ============================================================================
FONDO, TEXTO_COLOR, ORO = "#0b0b0e", "#e8e4d8", "#d4a017"


class Juego:
    """Ventana principal: dibuja escenas, muestra el texto y gestiona los botones y el teclado."""

    def __init__(self, raiz, nodos):
        self.raiz, self.nodos = raiz, nodos
        raiz.title("Los Soprano: Estado de Pánico")
        raiz.configure(bg=FONDO)
        raiz.resizable(False, False)
        self.lienzo = tk.Canvas(raiz, width=W, height=H, bg="black", highlightthickness=0)
        self.lienzo.pack()
        marco = tk.Frame(raiz, bg=FONDO, padx=24, pady=6)
        marco.pack(fill="both", expand=True)
        self.lbl_cap = tk.Label(marco, text="", fg=ORO, bg=FONDO, font=("Georgia", 11, "bold"), anchor="w")
        self.lbl_cap.pack(fill="x")
        self.lbl_texto = tk.Label(marco, text="", wraplength=940, justify="left", anchor="nw", height=6,
                                  font=("Georgia", 15), fg=TEXTO_COLOR, bg=FONDO)
        self.lbl_texto.pack(fill="x")
        self.lbl_aviso = tk.Label(marco, text="", fg="#e05050", bg=FONDO, font=("Arial", 11, "bold"), anchor="w")
        self.lbl_aviso.pack(fill="x")
        self.marco_ops = tk.Frame(marco, bg=FONDO)
        self.marco_ops.pack(fill="x")
        tk.Label(marco, text="Teclas 1-9: elegir  ·  Espacio o clic en el texto: saltar  ·  M: sonido",
                 fg="#a8a1a8", bg=FONDO, font=("Arial", 9)).pack(pady=(6, 0))
        self.lbl_texto.bind("<Button-1>", lambda e: self.terminar_texto())
        raiz.bind("<Key>", self.tecla)
        self.motor, self.nodo = None, None
        self.acciones, self.anim = [], defaultdict(list)
        self.escribiendo = self.bloqueado = False
        self.sonido, self.tick = True, 0
        self.audio = Audio(raiz.bell)
        raiz.protocol("WM_DELETE_WINDOW", self.cerrar)
        self.trabajo, self.texto_completo, self.indice = None, "", 0
        self.reanudar_musica = None
        self.al_terminar, self.cap_actual, self.cambios = (lambda: None), None, ""
        self.pantalla_titulo()
        self.animar()

    # ---------- pantallas ----------
    def pantalla_titulo(self):
        self.motor, self.nodo, self.cap_actual = None, None, None
        self.escribiendo = self.bloqueado = False
        self.limpiar_opciones()
        self.dibujar_escena("ciudad")
        self.lienzo.delete("ret", "hud", "fade", "tarjeta")
        c = self.lienzo
        c.create_rectangle(139, 82, 869, 269, fill="#08090f", outline="", tags="hud")
        c.create_rectangle(135, 76, 865, 263, fill="#17121c", outline="#a77549", width=2, tags="hud")
        c.create_line(174, 173, 826, 173, fill="#75434a", tags="hud")
        c.create_text(W / 2, 125, text="LOS SOPRANO", fill="#f1c684", font=("Georgia", 56, "bold"), tags="hud")
        c.create_text(W / 2, 195, text="E S T A D O   D E   P Á N I C O", fill="#e8e4d8",
                      font=("Georgia", 20, "bold"), tags="hud")
        c.create_text(W / 2, 232, text="Aventura de decisiones · 312 decisiones · 9 finales", fill="#9a9aa2",
                      font=("Arial", 11), tags="hud")
        self.lbl_cap.config(text="")
        self.lbl_texto.config(text="Eres Tony Soprano, jefe de la mafia en Nueva Jersey, con ataques de pánico y una "
                                   "doble vida. Cada decisión cambia tu historia. ¿Podrás cambiar... o solo sobrevivir?")
        self.lbl_aviso.config(text="")
        self.mostrar_botones([("NUEVA PARTIDA", self.nueva_partida), ("SALIR", self.cerrar)])
        self.sonar("bienvenida")

    def nueva_partida(self):
        self.cancelar_reanudacion()
        self.audio.detener()
        self.sonar("inicio")
        apodo = self.pedir_apodo()
        self.motor = Motor(self.nodos, apodo)
        self.cap_actual = None
        self.mostrar_nodo(self.motor.resolver("intro"))

    def pedir_apodo(self):
        """Pide el apodo del jugador y repite la pregunta mientras el dato sea inválido."""
        while True:
            dato = simpledialog.askstring("Los Soprano", "Escribe tu apodo (2 a 12 letras):", parent=self.raiz)
            if dato is None:
                return "Jefe"
            dato = dato.strip()
            if re.fullmatch(r"[A-Za-zÁÉÍÓÚÜáéíóúüñÑ ]{2,12}", dato):
                return dato
            messagebox.showwarning("Dato inválido", "Usa solo letras y espacios (entre 2 y 12 caracteres).",
                                   parent=self.raiz)

    def mostrar_nodo(self, nodo):
        self.nodo = nodo
        cap = capitulo_de(nodo["id"])
        if nodo["tipo"] != "fin" and cap != self.cap_actual:
            self.cap_actual = cap
            self.tarjeta_capitulo(cap, lambda: self.pintar(nodo))
        else:
            self.pintar(nodo)

    def tarjeta_capitulo(self, cap, despues):
        self.bloqueado = True
        self.limpiar_opciones()
        self.lbl_texto.config(text="")
        titulo, subtitulo = CAPITULOS[cap]
        c = self.lienzo
        c.create_rectangle(0, 0, W, H, fill="black", tags="tarjeta")
        c.create_text(W / 2, 140, text=titulo, fill=ORO, font=("Georgia", 40, "bold"), tags="tarjeta")
        c.create_text(W / 2, 200, text=subtitulo, fill="#e8e4d8", font=("Georgia", 18, "italic"), tags="tarjeta")
        self.sonar("capitulo")

        def seguir():
            c.delete("tarjeta")
            self.bloqueado = False
            despues()
        self.raiz.after(1700, seguir)

    def pintar(self, nodo):
        """Dibuja escena, retrato y medidores del nodo, y empieza a escribir su texto."""
        self.limpiar_opciones()
        self.dibujar_escena(nodo["bg"])
        self.lienzo.delete("ret")
        dibujar_retrato(self.lienzo, nodo["who"])
        self.dibujar_hud()
        self.fundido()
        titulo, _ = CAPITULOS[capitulo_de(nodo["id"])]
        self.lbl_cap.config(text=titulo)
        texto = render_texto(nodo["texto"], self.motor.estado)
        if nodo["tipo"] == "fin":
            texto = f"★ {nodo['titulo'].upper()} ★\n\n{texto}"
        self.aviso(self.cambios or "", "#9ad49a")
        self.escribir(texto, self.mostrar_acciones)

    def mostrar_acciones(self):
        if self.nodo["tipo"] == "fin":
            self.mostrar_final()
            return
        visibles = self.motor.opciones_visibles(self.nodo)
        acciones = []
        for o in visibles:
            marca = "★ " if o["req"] else ""
            acciones.append((marca + render_texto(o["texto"], self.motor.estado), lambda o=o: self.elegir(o)))
        self.mostrar_botones(acciones)
        peligros = [ETIQUETAS[k] for k, v in self.motor.estado.stats.items()
                    if (k == "fbi" and v >= 80) or (k != "fbi" and v <= 15 and k != "dinero")]
        if peligros:
            self.aviso("¡PELIGRO! Al límite: " + ", ".join(peligros), "#ff7a3a")
            self.sonar("alerta")

    def mostrar_final(self):
        e = self.motor.estado
        resumen = (f"{e.apodo} · {e.decisiones} decisiones tomadas  |  " +
                   "  ".join(f"{ETIQUETAS[k]} {v}" for k, v in e.stats.items()))
        self.aviso(resumen, ORO)
        self.guardar_ruta()
        self.sonar("fin")
        self.mostrar_botones([("JUGAR DE NUEVO", self.pantalla_titulo), ("SALIR", self.cerrar)])

    def guardar_ruta(self):
        """Guarda la ruta recorrida (evidencia para la coevaluación)."""
        e = self.motor.estado
        try:
            with open("ruta_recorrida.txt", "w", encoding="utf-8") as f:
                f.write(f"Jugador: {e.apodo}\nFinal: {self.nodo['titulo']}\nDecisiones: {e.decisiones}\n")
                f.write(f"Medidores finales: {e.stats}\nBanderas: {sorted(e.flags)}\n")
                f.write("Ruta: " + " -> ".join(e.ruta) + "\n")
        except OSError:
            pass

    # ---------- elecciones ----------
    def elegir(self, opcion):
        if self.escribiendo or self.bloqueado:
            return
        antes = dict(self.motor.estado.stats)
        self.sonar("elige")
        nodo = self.motor.elegir(opcion)
        cambios = [f"{ETIQUETAS[k]} {self.motor.estado.stats[k] - antes[k]:+d}"
                   for k in antes if self.motor.estado.stats[k] != antes[k]]
        self.cambios = "  ·  ".join(cambios)
        self.mostrar_nodo(nodo)

    def tecla(self, ev):
        """Teclado: valida la entrada; cualquier tecla inválida vuelve a pedir una opción."""
        if ev.keysym in ("m", "M"):
            self.sonido = not self.sonido
            self.cancelar_reanudacion()
            if not self.sonido:
                self.audio.detener()
            elif self.motor is None:
                self.sonar("bienvenida")
            self.aviso("Sonido " + ("activado" if self.sonido else "silenciado"), "#c1afb3")
            return
        if self.bloqueado:
            return
        if self.escribiendo:
            self.terminar_texto()
            return
        match ev.keysym:
            case "Escape":
                if messagebox.askyesno("Salir", "¿Quieres salir del juego?", parent=self.raiz):
                    self.cerrar()
            case _:
                if not ev.char or not ev.char.isprintable() or ev.char.isspace() or not self.acciones:
                    return
                if ev.char in "123456789" and int(ev.char) <= len(self.acciones):
                    self.acciones[int(ev.char) - 1]()
                else:
                    self.aviso(f"Opción inválida «{ev.char}». Elige un número del 1 al {len(self.acciones)}.")
                    self.sonar("alerta")
                    if self.motor is None and self.sonido:
                        if self.reanudar_musica is not None:
                            self.raiz.after_cancel(self.reanudar_musica)
                        self.reanudar_musica = self.raiz.after(700, self.retomar_musica)

    # ---------- widgets ----------
    def limpiar_opciones(self):
        for w in self.marco_ops.winfo_children():
            w.destroy()
        self.acciones = []

    def mostrar_botones(self, lista):
        self.limpiar_opciones()
        self.acciones = [cb for _, cb in lista]
        for i, (texto, cb) in enumerate(lista, 1):
            b = tk.Button(self.marco_ops, text=f"{i}.  {texto}", command=cb, anchor="w", justify="left",
                          wraplength=910, font=("Arial", 12), bg="#292330", fg="#f6ebdb",
                          activebackground="#7a1f1f", activeforeground="white", relief="flat",
                          padx=12, pady=5, cursor="hand2")
            b.pack(fill="x", pady=2)
            b.bind("<Enter>", lambda e, b=b: b.config(bg="#453144"))
            b.bind("<Leave>", lambda e, b=b: b.config(bg="#292330"))

    def aviso(self, texto, color="#e05050"):
        self.lbl_aviso.config(text=texto, fg=color)

    # ---------- texto con efecto máquina de escribir ----------
    def escribir(self, texto, al_terminar):
        self.texto_completo, self.indice = texto, 0
        self.escribiendo, self.al_terminar = True, al_terminar
        self.lbl_texto.config(text="")
        self.paso_escritura()

    def paso_escritura(self):
        if not self.escribiendo:
            return
        self.indice += 3
        self.lbl_texto.config(text=self.texto_completo[:self.indice])
        if self.indice >= len(self.texto_completo):
            self.terminar_texto()
        else:
            self.trabajo = self.raiz.after(16, self.paso_escritura)

    def terminar_texto(self):
        if not self.escribiendo:
            return
        self.escribiendo = False
        if self.trabajo:
            self.raiz.after_cancel(self.trabajo)
            self.trabajo = None
        self.lbl_texto.config(text=self.texto_completo)
        self.al_terminar()

    # ---------- dibujo y animación ----------
    def dibujar_escena(self, nombre):
        self.lienzo.delete("esc")
        self.anim = defaultdict(list)
        ESCENAS.get(nombre, esc_ciudad)(self.lienzo, self.anim)
        self.lienzo.tag_lower("esc")

    def dibujar_hud(self):
        c = self.lienzo
        c.delete("hud")
        c.create_rectangle(15, 15, 267, 141, fill="#090910", outline="", tags="hud")
        c.create_rectangle(10, 10, 262, 136, fill="#171520", outline="#a8842c", tags="hud")
        for i, (k, v) in enumerate(self.motor.estado.stats.items()):
            y = 26 + i * 22
            c.create_text(18, y, anchor="w", text=ETIQUETAS[k], fill="#e8e4d8", font=("Arial", 9, "bold"), tags="hud")
            c.create_rectangle(112, y - 6, 252, y + 6, fill="#222228", outline="", tags="hud")
            if v:
                extremo = 112 + 112 * v / 100
                c.create_rectangle(112, y - 6, extremo, y + 6, fill=COLORES[k], outline="", tags="hud")
                c.create_line(112, y - 5, extremo, y - 5, fill=mezcla(COLORES[k], "#ffffff", 0.25), tags="hud")
            c.create_text(246, y, anchor="e", text=str(v), fill="#f3e8d4",
                          font=("Arial", 9, "bold"), tags="hud")

    def fundido(self, paso=0):
        c = self.lienzo
        c.delete("fade")
        if paso >= 4:
            return
        c.create_rectangle(0, 0, W, H, fill="black", stipple=("gray75", "gray50", "gray25", "gray12")[paso],
                           tags="fade")
        self.raiz.after(45, lambda: self.fundido(paso + 1))

    def animar(self):
        """Bucle de animación: neón parpadeante, estrellas, patos, monitor cardíaco y carretera."""
        self.tick += 1
        t, c, an = self.tick, self.lienzo, self.anim
        for it in an.get("neon", []):
            if random.random() < 0.08:
                c.itemconfig(it, fill=random.choice(["#ff4fa0", "#7a2050", "#ffb0d8"]))
        for it in an.get("estrella", []):
            if random.random() < 0.04:
                c.itemconfig(it, fill=random.choice(["#ffffff", "#8888aa"]))
        if an.get("pato"):
            c.move("pato", math.sin(t / 9) * 0.9, 0)
        for it, x0, y0, ancho in an.get("latido", []):
            pts = []
            for x in range(0, ancho, 4):
                fase = (x - t * 5) % 80
                dy = -40 if 20 <= fase < 28 else (24 if 28 <= fase < 36 else 0)
                pts += [x0 + x, y0 + dy]
            c.coords(it, *pts)
        for item in an.get("raya", []):
            item[1] = (item[1] + 0.035) % 1
            p = item[1]
            y = 150 + p * p * 110
            ancho, alto = 3 + p * 22, 3 + p * 20
            c.coords(item[0], 500 - ancho / 2, y, 500 + ancho / 2, y + alto)
        self.raiz.after(90, self.animar)

    def sonar(self, tipo):
        if self.sonido:
            self.audio.reproducir(tipo)

    def retomar_musica(self):
        self.reanudar_musica = None
        self.sonar("bienvenida")

    def cancelar_reanudacion(self):
        if self.reanudar_musica is not None:
            self.raiz.after_cancel(self.reanudar_musica)
            self.reanudar_musica = None

    def cerrar(self):
        self.cancelar_reanudacion()
        self.audio.cerrar()
        self.raiz.destroy()


# ============================================================================
# 8. PROGRAMA PRINCIPAL
# ============================================================================
def main():
    nodos = cargar_historia(TEXTO_HISTORIA)
    if "--verificar" in sys.argv:
        sys.exit(verificar(nodos))
    if "--simular" in sys.argv:
        i = sys.argv.index("--simular")
        simular(nodos, int(sys.argv[i + 1]) if len(sys.argv) > i + 1 else 200)
        return
    if tk is None:
        print("No se encontró Tkinter. Instálalo (en Linux: sudo apt install python3-tk) y vuelve a intentar.")
        sys.exit(1)
    raiz = tk.Tk()
    Juego(raiz, nodos)
    raiz.mainloop()


if __name__ == "__main__":
    main()
