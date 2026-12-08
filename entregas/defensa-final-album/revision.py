"""Revisión automática del layout de cada diapositiva.

`Base` la llama en cada corte cuando `REVISAR_LAYOUT=1`. Mira el estado final de
la diapositiva y anota en `salida/revision/<Escena>.txt`:

- texto que cruza el borde de una caja o queda pegado a él, por dentro o por fuera;
- cajas que se pisan sin que una contenga a la otra;
- textos superpuestos;
- flechas cuya punta cae sobre un texto, que atraviesan un texto o cuya punta
  no llega a ningún objeto (destino poco claro);
- objetos que se salen del cuadro.

Es una heurística sobre cajas alineadas a los ejes: sirve para encontrar
candidatos, que después se miran en el render.
"""

from __future__ import annotations

import pathlib
import re

import numpy as np
from manim import Arrow, Circle, Dot, Ellipse, Line, MarkupText, Rectangle, Text, VMobject, config

MARGEN = 0.04       # aire mínimo entre un texto y el borde de su caja
AFUERA = 0.05       # aire mínimo entre un texto de afuera y el borde de una caja
TOCA = 0.015        # superposición mínima para contar
LEJOS = 0.3         # distancia de la punta al objeto más cercano para considerarla sin destino

_abiertos: set[str] = set()


def _caja_de(m) -> tuple[float, float, float, float]:
    return (m.get_left()[0], m.get_bottom()[1], m.get_right()[0], m.get_top()[1])


def _visible(m) -> bool:
    fam = [x for x in m.get_family() if len(x.points) > 0]
    if not fam:
        return False
    op = 0.0
    for x in fam:
        op = max(op, float(x.get_fill_opacity()), float(x.get_stroke_opacity()) if x.get_stroke_width() > 0 else 0.0)
    return op > 0.05


def _inter(a, b) -> float:
    w = min(a[2], b[2]) - max(a[0], b[0])
    h = min(a[3], b[3]) - max(a[1], b[1])
    return max(0.0, w) * max(0.0, h) if (w > TOCA and h > TOCA) else 0.0


def _dentro(a, b, margen: float = 0.0) -> bool:
    """a dentro de b, con margen."""
    return a[0] >= b[0] + margen and a[1] >= b[1] + margen and a[2] <= b[2] - margen and a[3] <= b[3] - margen


def _separacion(a, b) -> float:
    """Distancia entre dos rectángulos que no se tocan (0 si se tocan)."""
    dx = max(b[0] - a[2], a[0] - b[2], 0.0)
    dy = max(b[1] - a[3], a[1] - b[3], 0.0)
    return float(np.hypot(dx, dy))


def _margen_interior(a, b) -> float:
    return min(a[0] - b[0], a[1] - b[1], b[2] - a[2], b[3] - a[3])


def _dist_punto_caja(p, c) -> float:
    dx = max(c[0] - p[0], 0, p[0] - c[2])
    dy = max(c[1] - p[1], 0, p[1] - c[3])
    if dx == 0 and dy == 0:  # adentro: distancia al borde
        return min(p[0] - c[0], c[2] - p[0], p[1] - c[1], c[3] - p[1])
    return float(np.hypot(dx, dy))


def _en(p, c, holgura: float = 0.0) -> bool:
    return c[0] - holgura <= p[0] <= c[2] + holgura and c[1] - holgura <= p[1] <= c[3] + holgura


def _texto(m) -> str:
    s = getattr(m, "text", None) or getattr(m, "original_text", "") or "?"
    s = re.sub(r"<[^>]+>", "", str(s)).replace("\n", " ")
    return (s[:38] + "…") if len(s) > 39 else s


def _desc_caja(c) -> str:
    return f"caja {c[2] - c[0]:.2f}×{c[3] - c[1]:.2f} en ({(c[0] + c[2]) / 2:+.2f},{(c[1] + c[3]) / 2:+.2f})"


def revisar(escena, nombre: str, n: int) -> None:
    familia = []
    vistos = set()
    for top in escena.mobjects:
        for m in top.get_family():
            if id(m) not in vistos:
                vistos.add(id(m))
                familia.append(m)

    textos, cajas, flechas, objetos = [], [], [], []
    for m in familia:
        if isinstance(m, (Text, MarkupText)):
            if _visible(m) and m.width > 0.01:
                textos.append((m, _caja_de(m)))
            continue
        if isinstance(m, Rectangle):
            if not _visible(m):
                continue
            c = _caja_de(m)
            con_borde = m.get_stroke_width() > 0.5 and m.get_stroke_opacity() > 0.05
            if con_borde and (c[2] - c[0]) > 0.25 and (c[3] - c[1]) > 0.2:
                cajas.append((m, c))
            objetos.append(c)
            continue
        if getattr(m, "tip", None) is not None and isinstance(m, VMobject) and _visible(m):
            if isinstance(m, Arrow) or (hasattr(m, "has_tip") and m.has_tip()):
                flechas.append(m)
                continue
        if isinstance(m, (Circle, Dot, Ellipse, Line)) and _visible(m):
            objetos.append(_caja_de(m))  # una línea (una rama, un eje) también es un destino válido

    problemas: list[str] = []

    # Texto contra caja
    for t, ct in textos:
        for r, cr in cajas:
            if _inter(ct, cr) == 0:
                if _separacion(ct, cr) < AFUERA:
                    problemas.append(f"texto pegado por fuera: «{_texto(t)}» junto a {_desc_caja(cr)} "
                                     f"(aire {_separacion(ct, cr):.3f})")
                continue
            if _dentro(ct, cr, MARGEN):
                continue
            if _dentro(ct, cr):
                problemas.append(f"texto pegado al borde: «{_texto(t)}» en {_desc_caja(cr)} "
                                 f"(aire {_margen_interior(ct, cr):.3f})")
            elif _dentro(cr, ct):
                continue  # la caja es un adorno dentro del texto
            else:
                problemas.append(f"texto cruza el borde: «{_texto(t)}» y {_desc_caja(cr)}")

    # Caja contra caja
    for i in range(len(cajas)):
        for j in range(i + 1, len(cajas)):
            a, b = cajas[i][1], cajas[j][1]
            if _inter(a, b) == 0:
                continue
            if np.allclose(a, b, atol=0.02):
                continue
            if _dentro(a, b) or _dentro(b, a):
                chica, grande = (a, b) if _dentro(a, b) else (b, a)
                aire = _margen_interior(chica, grande)
                if aire < 0.03:
                    problemas.append(f"caja pegada al borde de otra: {_desc_caja(chica)} dentro de {_desc_caja(grande)}")
                continue
            problemas.append(f"cajas se pisan: {_desc_caja(a)} y {_desc_caja(b)}")

    # Texto contra texto
    for i in range(len(textos)):
        for j in range(i + 1, len(textos)):
            (ta, a), (tb, b) = textos[i], textos[j]
            if _inter(a, b) > 0.004 and not (_dentro(a, b) or _dentro(b, a)):
                problemas.append(f"textos superpuestos: «{_texto(ta)}» y «{_texto(tb)}»")

    # Flechas
    todos = [c for _, c in textos] + [c for _, c in cajas] + objetos
    for f in flechas:
        punta = f.tip.tip_point if hasattr(f.tip, "tip_point") else f.get_end()
        inicio = f.get_start()
        for t, ct in textos:
            if _en(punta, ct, 0.02):
                problemas.append(f"punta de flecha sobre texto «{_texto(t)}»")
            else:
                for k in np.linspace(0.15, 0.85, 15):
                    p = inicio + (punta - inicio) * k
                    if _en(p, ct, -0.01):
                        problemas.append(f"flecha atraviesa el texto «{_texto(t)}»")
                        break
        caja_f = _caja_de(f)
        cercanos = [_dist_punto_caja(punta, c) for c in todos
                    if not (_dentro(c, caja_f, -0.05))]  # no contar la propia flecha
        if not cercanos or min(abs(d) for d in cercanos) > LEJOS:
            problemas.append(f"flecha sin destino claro: punta en ({punta[0]:+.2f},{punta[1]:+.2f})")

    # Fuera de cuadro
    ancho, alto = config.frame_width / 2 - 0.05, config.frame_height / 2 - 0.05
    for m, c in textos + cajas:
        if c[0] < -ancho or c[2] > ancho or c[1] < -alto or c[3] > alto:
            problemas.append(f"fuera de cuadro: {_texto(m) if isinstance(m, (Text, MarkupText)) else _desc_caja(c)}")

    destino = pathlib.Path(__file__).parent / "salida" / "revision" / f"{nombre}.txt"
    destino.parent.mkdir(parents=True, exist_ok=True)
    modo = "a" if nombre in _abiertos else "w"
    _abiertos.add(nombre)
    with destino.open(modo) as fh:
        unicos = list(dict.fromkeys(problemas))
        fh.write(f"## {nombre} · diapositiva {n} · {len(unicos)} avisos\n")
        for p in unicos:
            fh.write(f"- {p}\n")
