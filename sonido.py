"""Sintetiza y reproduce la música original y los efectos del juego."""

from array import array
from math import exp, pi, sin
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import wave

try:
    import winsound
except ImportError:
    winsound = None

FRECUENCIA = 22050
CARPETA_JUEGO = Path(sys.executable if getattr(sys, "frozen", False) else __file__).resolve().parent
EFECTOS = {
    "inicio": (98, 147, 196),
    "elige": (440, 588),
    "alerta": (164, 123, 98),
    "capitulo": (110, 165, 220, 262),
    "fin": (220, 165, 130, 98),
}


def crear_wav(archivo, notas, pulso, tema=False):
    """Crea un WAV mono con ataque y caída suaves en cada nota."""
    muestras = array("h")
    for indice, nota in enumerate(notas):
        for cuadro in range(round(pulso * FRECUENCIA)):
            t = cuadro / FRECUENCIA
            ataque = min(1, t / 0.012, (pulso - t) / 0.025)
            fase = 2 * pi * nota * t
            tono = sin(fase) + 0.25 * sin(2 * fase) + 0.10 * sin(3 * fase)
            if tema:
                bajo = 0 if indice % 2 else sin(2 * pi * (52 + 67 * exp(-32 * t)) * t) * exp(-14 * t)
                tono = tono * exp(-4 * t) + 0.9 * bajo + 0.2 * sin(fase / 2)
            muestras.append(int(9200 * ataque * tono))
    with wave.open(str(archivo), "wb") as audio:
        audio.setparams((1, 2, FRECUENCIA, 0, "NONE", ""))
        audio.writeframes(muestras.tobytes())


class Audio:
    def __init__(self, timbre):
        self.timbre = timbre
        self.temporal = None

    def reproducir(self, tipo):
        if winsound is None:
            if tipo in ("inicio", "alerta", "fin"):
                self.timbre()
            return
        try:
            if self.temporal is None:
                self.temporal = TemporaryDirectory(prefix="estado-de-panico-audio-")
            archivo = Path(self.temporal.name) / (tipo + ".wav")
            bucle = tipo == "bienvenida"
            tema_externo = CARPETA_JUEGO / "bienvenida.wav"
            if bucle and tema_externo.is_file():
                archivo = tema_externo
            if not archivo.exists():
                if bucle:
                    # Bajo cromático en cuatro compases con percusión sintetizada.
                    crear_wav(archivo, (82, 82, 98, 82, 110, 98, 87, 73,
                                        82, 123, 110, 82, 73, 87, 98, 73), 0.32, tema=True)
                else:
                    crear_wav(archivo, EFECTOS[tipo], 0.065 if tipo == "elige" else 0.22)
            opciones = winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_NODEFAULT
            winsound.PlaySound(str(archivo), opciones | (winsound.SND_LOOP if bucle else 0))
        except (OSError, RuntimeError):
            self.timbre()

    def detener(self):
        if winsound is not None and self.temporal is not None:
            winsound.PlaySound(None, 0)

    def cerrar(self):
        self.detener()
        if self.temporal is not None:
            self.temporal.cleanup()
            self.temporal = None
