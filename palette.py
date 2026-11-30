"""Compatibilidad con las referencias anteriores a estilos.py."""
from estilos import COLORES, PARES, contraste, luminancia

__all__ = ["COLORES", "PARES", "contraste", "luminancia"]


if __name__ == "__main__":
    for fg, bg, minimo in PARES:
        print(f"{fg:14} / {bg:8} {contraste(COLORES[fg], COLORES[bg]):.2f}:1 (mínimo {minimo})")
