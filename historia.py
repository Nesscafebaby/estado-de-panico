# -*- coding: utf-8 -*-
"""Une las cuatro partes del guion en un solo texto que lee el motor (juego.py)."""

from historia_a import TEXTO as PARTE_A
from historia_b import TEXTO as PARTE_B
from historia_c import TEXTO as PARTE_C
from historia_d import TEXTO as PARTE_D

TEXTO_HISTORIA = "\n".join([PARTE_A, PARTE_B, PARTE_C, PARTE_D])
