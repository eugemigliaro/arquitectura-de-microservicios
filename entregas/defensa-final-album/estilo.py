"""Estilo compartido de la presentación de la defensa final del Álbum 2026.

Todas las escenas importan desde acá la paleta, las tipografías, los helpers
de dibujo y la clase `Base`, que agrega encabezado de sección, título y notas
del presentador a cada diapositiva de manim-slides.

Las diapositivas son apoyo visual: nada de consigna, pesos, oradores ni
fuentes en pantalla. Eso va en las notas del presentador y en `guion.md`.

Con `REVISAR_LAYOUT=1` cada corte de diapositiva corre `revision.revisar`,
que anota en `salida/revision/<Escena>.txt` textos que cruzan bordes, cajas
que se pisan, textos superpuestos y flechas sin destino claro.
"""

from __future__ import annotations

import os

import numpy as np
from manim import (
    BOLD,
    DOWN,
    LEFT,
    ORIGIN,
    PI,
    RIGHT,
    UL,
    UP,
    UR,
    Arc,
    Arrow,
    Circle,
    DashedLine,
    DecimalNumber,
    Dot,
    Ellipse,
    FadeIn,
    FadeOut,
    FadeTransform,
    LaggedStart,
    Line,
    ManimColor,
    MarkupText,
    Rectangle,
    RoundedRectangle,
    Text,
    VGroup,
    VMobject,
    config,
)
from manim_slides import Slide

# --------------------------------------------------------------------------
# Paleta
# --------------------------------------------------------------------------

BG = "#0F1419"
FG = "#E6EDF3"
MUTED = "#8B949E"
DIM = "#484F58"
GRID = "#30363D"
HL = "#FFD33D"   # resaltado
OK = "#3FB950"   # correcto, garantizado
BAD = "#F85149"  # falla, rechazo
WARN = "#F0883E"  # apartada, en curso, atraso

# Un color por servicio, el mismo en todas las diapositivas.
C_ACC = "#BC8CFF"  # acceso-e-identidad
C_COL = "#E3B341"  # coleccion-y-sobres (dueño de las copias)
C_INT = "#58A6FF"  # intercambios (coordinador)
C_RET = "#F778BA"  # retos-y-promociones
C_PAN = "#2BD4C4"  # panorama-del-coleccionista
C_SUP = "#A5B4C7"  # supervision-operativa
C_KAF = "#FF8C42"  # Kafka y eventos
C_GW = "#C9D1D9"   # gateway
C_GIT = "#F05133"  # Git / GitLab
C_ARGO = "#EF7B4D"

SERVICIOS = {
    "acceso-e-identidad": C_ACC,
    "coleccion-y-sobres": C_COL,
    "intercambios": C_INT,
    "retos-y-promociones": C_RET,
    "panorama-del-coleccionista": C_PAN,
    "supervision-operativa": C_SUP,
}

SANS = "Inter"
MONO = "Ubuntu Mono"

config.background_color = ManimColor(BG)

INTEGRANTES = "Pablo Gorostiaga · Francisco Costa · Franco Nicolás Branda · Eugenio Migliaro"


# --------------------------------------------------------------------------
# Texto
# --------------------------------------------------------------------------

def T(s: str, size: float = 26, color=FG, weight="NORMAL", font: str = SANS, **kw) -> Text:
    return Text(s, font=font, font_size=size, color=color, weight=weight, **kw)


def TB(s: str, size: float = 26, color=FG, **kw) -> Text:
    return T(s, size=size, color=color, weight=BOLD, **kw)


def M(s: str, size: float = 22, color=FG, **kw) -> Text:
    return Text(s, font=MONO, font_size=size, color=color, **kw)


class Cifra(Text):
    """Dígito de los contadores animados, en Inter, para no mezclarlos con la tipografía de LaTeX."""

    def __init__(self, s: str, **kw):
        kw.setdefault("font", SANS)
        super().__init__(s, **kw)


def numero(v: float, size: float = 30, color=FG, decimales: int = 0) -> DecimalNumber:
    """Número animable (set_value, ChangeDecimalToValue) con la tipografía del resto del deck."""
    return DecimalNumber(v, num_decimal_places=decimales, mob_class=Cifra, font_size=size, color=color)


def MK(s: str, size: float = 24, color=FG, font: str = SANS, **kw) -> MarkupText:
    """Texto con marcado de Pango: <b>, <i>, <span foreground="#...">."""
    return MarkupText(s, font=font, font_size=size, color=color, **kw)


def col(s: str, color: str) -> str:
    """Fragmento coloreado para MarkupText."""
    return f'<span foreground="{color}">{s}</span>'


def b(s: str) -> str:
    return f"<b>{s}</b>"


def mono(s: str) -> str:
    return f'<span font_family="{MONO}">{s}</span>'


def ajustar(mob, ancho: float | None = None, alto: float | None = None):
    """Achica el objeto si se pasa del ancho o el alto indicados."""
    if ancho is not None and mob.width > ancho:
        mob.scale_to_fit_width(ancho)
    if alto is not None and mob.height > alto:
        mob.scale_to_fit_height(alto)
    return mob


def vlista(items, buff: float = 0.22, aligned_edge=LEFT) -> VGroup:
    g = VGroup(*items)
    g.arrange(DOWN, buff=buff, aligned_edge=aligned_edge)
    return g


def viñetas(items: list[str], size: float = 24, color=FG, punto=HL, buff: float = 0.26,
            ancho: float = 12.0) -> VGroup:
    """Lista con viñetas; cada ítem admite marcado de Pango."""
    filas = []
    for it in items:
        dot = Dot(radius=0.045, color=punto)
        txt = MK(it, size=size, color=color)
        ajustar(txt, ancho - 0.4)
        dot.next_to(txt, LEFT, buff=0.18).align_to(txt, UP).shift(DOWN * 0.13 * size / 24)
        filas.append(VGroup(dot, txt))
    g = VGroup(*filas).arrange(DOWN, buff=buff, aligned_edge=LEFT)
    return g


# --------------------------------------------------------------------------
# Formas
# --------------------------------------------------------------------------

def caja(label: str | None, color=FG, w: float = 2.6, h: float = 0.9, size: float = 22,
         sub: str | None = None, sub_size: float = 15, fill: float = 0.12, font: str = MONO,
         radio: float = 0.12, stroke: float = 2.5, label_color=FG) -> VGroup:
    r = RoundedRectangle(width=w, height=h, corner_radius=radio, stroke_color=color,
                         stroke_width=stroke, fill_color=color, fill_opacity=fill)
    g = VGroup(r)
    if label:
        t = T(label, size=size, color=label_color, font=font)
        ajustar(t, w - 0.25)
        if sub:
            s = T(sub, size=sub_size, color=MUTED)
            ajustar(s, w - 0.25)
            grupo = VGroup(t, s).arrange(DOWN, buff=0.08)
            ajustar(grupo, alto=h - 0.12)
            grupo.move_to(r)
            g.add(grupo)
        else:
            t.move_to(r)
            g.add(t)
    return g


def servicio(nombre: str, w: float = 2.9, h: float = 0.72, size: float = 20, sub: str | None = None) -> VGroup:
    return caja(nombre, SERVICIOS.get(nombre, FG), w=w, h=h, size=size, sub=sub)


def chip(label: str, color=FG, size: float = 16, font: str = MONO, fill: float = 0.18,
         pad_x: float = 0.18, pad_y: float = 0.08) -> VGroup:
    t = T(label, size=size, color=FG, font=font)
    r = RoundedRectangle(width=t.width + 2 * pad_x, height=t.height + 2 * pad_y,
                         corner_radius=min(0.12, (t.height + 2 * pad_y) / 2), stroke_color=color,
                         stroke_width=1.8, fill_color=color, fill_opacity=fill)
    t.move_to(r)
    return VGroup(r, t)


def cilindro(color=FG, w: float = 0.55, h: float = 0.5, label: str | None = None,
             size: float = 13) -> VGroup:
    top = Ellipse(width=w, height=w * 0.32, stroke_color=color, stroke_width=2,
                  fill_color=color, fill_opacity=0.35)
    full = Ellipse(width=w, height=w * 0.32).shift(DOWN * h)
    bottom = VMobject(stroke_color=color, stroke_width=2)
    bottom.pointwise_become_partial(full, 0.5, 1.0)
    body = Rectangle(width=w, height=h, stroke_width=0, fill_color=color,
                     fill_opacity=0.15).shift(DOWN * h / 2)
    left = Line(top.get_left(), top.get_left() + DOWN * h, stroke_color=color, stroke_width=2)
    right = Line(top.get_right(), top.get_right() + DOWN * h, stroke_color=color, stroke_width=2)
    g = VGroup(body, bottom, left, right, top)
    if label:
        t = T(label, size=size, color=MUTED)
        t.next_to(g, DOWN, buff=0.06)
        g.add(t)
    return g


def copia(cod: str, color=C_COL, ident: str | None = None, w: float = 1.0, h: float = 1.15,
          size: float = 17) -> VGroup:
    """Una copia de figurita: carta con el código de la figurita y su copiaId."""
    r = RoundedRectangle(corner_radius=0.09, width=w, height=h, stroke_color=color,
                         stroke_width=2.5, fill_color=color, fill_opacity=0.14)
    banda = RoundedRectangle(corner_radius=0.05, width=w - 0.16, height=0.16, stroke_width=0,
                             fill_color=color, fill_opacity=0.9)
    banda.move_to(r.get_top() + DOWN * 0.17)
    t = M(cod, size=size, color=FG)
    ajustar(t, w - 0.26)  # aire a los costados: el código no toca el borde de la carta
    t.move_to(r.get_center() + DOWN * 0.02)
    g = VGroup(r, banda, t)
    if ident:
        s = M(ident, size=11, color=MUTED)
        ajustar(s, w - 0.26)
        s.next_to(t, DOWN, buff=0.1)
        g.add(s)
    return g


def candado(color=WARN, s: float = 0.3, etiqueta: str | None = None, size: float = 14) -> VGroup:
    cuerpo = RoundedRectangle(corner_radius=0.04, width=s, height=s * 0.78, stroke_width=0,
                              fill_color=color, fill_opacity=1)
    arco = Arc(radius=s * 0.29, start_angle=0, angle=PI, stroke_color=color, stroke_width=3.5)
    arco.next_to(cuerpo, UP, buff=0)
    g = VGroup(arco, cuerpo)
    if etiqueta:
        t = M(etiqueta, size=size, color=color)
        t.next_to(g, RIGHT, buff=0.06)
        g.add(t)
    return g


def tilde(color=OK, s: float = 0.32, ancho: float = 5) -> VMobject:
    v = VMobject(stroke_color=color, stroke_width=ancho)
    v.set_points_as_corners([np.array([-0.5, 0.0, 0]), np.array([-0.15, -0.38, 0]),
                             np.array([0.55, 0.45, 0])])
    v.scale(s)
    return v


def cruz(color=BAD, s: float = 0.3, ancho: float = 5) -> VGroup:
    a = Line(np.array([-1, -1, 0]) * s / 2, np.array([1, 1, 0]) * s / 2, stroke_color=color, stroke_width=ancho)
    c = Line(np.array([-1, 1, 0]) * s / 2, np.array([1, -1, 0]) * s / 2, stroke_color=color, stroke_width=ancho)
    return VGroup(a, c)


def flecha(a, b_, color=MUTED, buff: float = 0.08, grosor: float = 3, punta: float = 0.17,
           punteada: bool = False) -> VMobject:
    pa = a.get_center() if hasattr(a, "get_center") else np.array(a)
    pb = b_.get_center() if hasattr(b_, "get_center") else np.array(b_)
    if punteada:
        ln = DashedLine(pa, pb, buff=buff, dash_length=0.11, stroke_color=color, stroke_width=grosor)
        ln.add_tip(tip_length=punta, tip_width=punta * 0.9)
        ln.get_tip().set_color(color)
        return ln
    return Arrow(pa, pb, buff=buff, color=color, stroke_width=grosor, tip_length=punta,
                 max_tip_length_to_length_ratio=0.3, max_stroke_width_to_length_ratio=8)


def flecha_bordes(a, b_, color=MUTED, buff: float = 0.08, **kw):
    """Flecha que sale del borde de `a` hacia el borde de `b`."""
    d = b_.get_center() - a.get_center()
    if np.linalg.norm(d) == 0:
        d = RIGHT
    start = a.get_boundary_point(d)
    end = b_.get_boundary_point(-d)
    return flecha(start, end, color=color, buff=buff, **kw)


def tabla(filas: list[list[str]], anchos: list[float], size: float = 19,
          encabezado: bool = True, pad: float = 0.1, colores: list | None = None,
          fuentes: list | None = None, separadores: bool = True) -> VGroup:
    """Tabla simple con MarkupText. Devuelve un VGroup de filas; cada fila es
    VGroup(celdas..., separador). Los saltos de línea se escriben a mano."""
    x0 = -sum(anchos) / 2
    y = 0.0
    filas_mob = VGroup()
    total = sum(anchos)
    for i, fila in enumerate(filas):
        celdas = VGroup()
        x = x0
        for j, s in enumerate(fila):
            es_enc = encabezado and i == 0
            color = MUTED if es_enc else (colores[j] if colores and colores[j] else FG)
            font = MONO if (fuentes and fuentes[j] == "mono" and not es_enc) else SANS
            t = MarkupText(s if s else " ", font=font, font_size=size * (0.85 if es_enc else 1),
                           color=color, weight=BOLD if es_enc else "NORMAL", line_spacing=0.8)
            ajustar(t, anchos[j] - 0.2)
            t.move_to(np.array([x + 0.05, y - pad, 0]), aligned_edge=UL)
            celdas.add(t)
            x += anchos[j]
        alto = max(c.height for c in celdas) + 2 * pad
        y -= alto
        fila_g = VGroup(*celdas)
        if separadores:
            ln = Line(np.array([x0, y, 0]), np.array([x0 + total, y, 0]),
                      stroke_color=GRID if not (encabezado and i == 0) else DIM, stroke_width=1.5)
            fila_g.add(ln)
        filas_mob.add(fila_g)
    filas_mob.move_to(ORIGIN)
    return filas_mob


def panel(w: float, h: float, color=GRID, titulo: str | None = None, color_titulo=MUTED,
          size: float = 16, fill: float = 0.04) -> VGroup:
    r = RoundedRectangle(width=w, height=h, corner_radius=0.14, stroke_color=color,
                         stroke_width=1.6, fill_color=color, fill_opacity=fill)
    g = VGroup(r)
    if titulo:
        t = T(titulo, size=size, color=color_titulo, weight=BOLD)
        t.next_to(r.get_corner(UL), DOWN + RIGHT, buff=0.14)
        g.add(t)
    return g


def estado(nombre: str, color, w: float = 2.5, h: float = 0.7, size: float = 20) -> VGroup:
    return caja(nombre, color, w=w, h=h, size=size, fill=0.16, radio=0.3)


def pulso(color=BAD, r: float = 0.1) -> VGroup:
    return VGroup(Circle(radius=r * 1.9, stroke_color=color, stroke_width=2, stroke_opacity=0.5),
                  Dot(radius=r, color=color))


# --------------------------------------------------------------------------
# Clase base de las escenas
# --------------------------------------------------------------------------

class Base(Slide):
    """Escena con encabezado de sección, título y notas del presentador."""

    seccion: str = ""
    color_seccion = HL
    # Invertir las animaciones largas en un solo proceso: el pool de procesos que usa
    # manim-slides para partirlas se traba (fork con hilos) y el render no termina nunca.
    max_duration_before_split_reverse = None

    def setup(self):
        super().setup()
        self.camera.background_color = ManimColor(BG)
        self.wait_time_between_slides = 0.1
        self._titulo = None
        self._enc = None
        self._n_diapo = 0
        self._jugadas = 0

    # -- notas y cortes -----------------------------------------------------

    def diapo(self, notas: str = "", **kw):
        """Corte de diapositiva: lo que sigue es una diapositiva nueva."""
        self._revisar()
        self.next_slide(notes=notas, **kw)

    def tear_down(self):
        self._revisar()
        super().tear_down()

    def _revisar(self):
        # Sin animaciones desde el último corte no hay diapositiva nueva (el primer corte de cada escena).
        if self.renderer.num_plays == self._jugadas:
            return
        self._jugadas = self.renderer.num_plays
        self._n_diapo += 1
        if os.environ.get("REVISAR_LAYOUT"):
            from revision import revisar
            revisar(self, type(self).__name__, self._n_diapo)

    # -- encabezado ---------------------------------------------------------

    def encabezado(self, animar: bool = True):
        g = T(self.seccion, size=16, color=self.color_seccion, weight=BOLD)
        g.to_corner(UR, buff=0.34)
        self._enc = g
        if animar:
            self.play(FadeIn(g, shift=DOWN * 0.1), run_time=0.5)
        else:
            self.add(g)
        return g

    # -- título ------------------------------------------------------------

    def titular(self, texto: str, size: float = 38, run_time: float = 0.7):
        t = T(texto, size=size, weight="SEMIBOLD")
        barra = Rectangle(width=0.09, height=t.height + 0.12, stroke_width=0,
                          fill_color=self.color_seccion, fill_opacity=1)
        g = VGroup(barra, t).arrange(RIGHT, buff=0.2)
        # El título no puede llegar al encabezado de sección (arriba a la derecha).
        borde = self._enc.get_left()[0] if self._enc is not None else config.frame_width / 2 - 0.4
        ajustar(g, borde - (-config.frame_width / 2 + 0.38) - 0.35)
        g.to_corner(UL, buff=0.38)
        if self._titulo is None:
            self.play(FadeIn(g, shift=RIGHT * 0.15), run_time=run_time)
        else:
            self.play(FadeTransform(self._titulo, g), run_time=run_time)
        self._titulo = g
        return g

    # -- limpieza ------------------------------------------------------------

    def despejar(self, *conservar, run_time: float = 0.5, titulo: bool = True):
        fijos = {id(m) for m in conservar}
        if self._enc is not None:
            fijos.add(id(self._enc))
        if titulo and self._titulo is not None:
            fijos.add(id(self._titulo))
        salen = [m for m in self.mobjects if id(m) not in fijos]
        if not titulo:
            self._titulo = None
        if salen:
            self.play(*[FadeOut(m) for m in salen], run_time=run_time)

    # -- diapositiva de demo -------------------------------------------------

    def demo(self, muestra: list[str], notas: str = ""):
        """Solo anuncia la demo y nombra lo que se va a ver; el paso a paso va en las notas y en guion.md."""
        self.diapo(notas)
        self.despejar(titulo=False)
        punto = pulso(BAD, r=0.14)
        rotulo = TB("Demo en vivo", size=54, color=FG)
        cab = VGroup(punto, rotulo).arrange(RIGHT, buff=0.4)
        chips = VGroup(*[chip(m, self.color_seccion, size=22, font=SANS, fill=0.1, pad_x=0.26, pad_y=0.12)
                         for m in muestra]).arrange(RIGHT, buff=0.3)
        ajustar(chips, 12.6)
        g = VGroup(cab, chips).arrange(DOWN, buff=0.7).move_to(ORIGIN)
        self.play(FadeIn(cab, shift=RIGHT * 0.2), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in chips], lag_ratio=0.15), run_time=0.8)
        self.play(punto[0].animate.scale(1.4).set_opacity(0), run_time=0.8)
