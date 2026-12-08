import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import *  # noqa: E402,F403

from estilo import *  # noqa: E402,F403

C_ACR = "#4FA3F7"


def etapa(nombre: str, lineas: str, color=C_ACR, w: float = 2.35, h: float = 1.25) -> VGroup:
    r = RoundedRectangle(width=w, height=h, corner_radius=0.12, stroke_color=color, stroke_width=2.2,
                         fill_color=color, fill_opacity=0.07)
    t = T(nombre, size=17, color=FG, weight=BOLD)
    d = T(lineas, size=12.5, color=MUTED, line_spacing=0.85)
    ajustar(d, w - 0.25)
    g = VGroup(t, d).arrange(DOWN, buff=0.1)
    ajustar(g, w - 0.2, h - 0.15)
    g.move_to(r)
    return VGroup(r, g)


class CiCd(Base):
    seccion = "CI/CD y operación"
    peso = "condición previa"
    bloque = "cicd"
    color_seccion = C_GIT

    def construct(self):
        self.encabezado(animar=False)
        self.pipeline()
        self.gates()
        self.una_imagen()
        self.prod_y_rollback()
        self.cue_demo()

    # ------------------------------------------------------------------
    def construir_etapas(self) -> VGroup:
        datos = [
            ("verificar", "runner y Docker\npruebas del código de CI"),
            ("servicios", "build · lint · unitarios\nfuncionales · cobertura > 80 %\naudit · publicación"),
            ("dev", "promover-dev\nverificar-dev: Synced,\nHealthy y smoke"),
            ("staging", "mismo digest · gate\npreparación · suite IT\ninvariante · limpieza"),
            ("prod", "promover-prod manual\naprobación de otra persona\nverificar-prod"),
        ]
        etapas = VGroup(*[etapa(n, d) for n, d in datos]).arrange(RIGHT, buff=0.22)
        etapas.move_to(np.array([0, 1.35, 0]))
        return etapas

    def pipeline(self):
        self.diapo(
            "El pipeline completo. Cinco etapas, cada una es un gate: si falla, lo siguiente no corre. La imagen se "
            "construye una sola vez y se publica en ACR por digest; promover es copiar ese digest al ambiente "
            "siguiente, nunca reconstruir."
        )
        self.titular("Del commit a prod sin tocar el cluster", "GitLab CI escribe Git · ArgoCD aplica · el CI solo lee el estado")
        etapas = self.construir_etapas()
        self.etapas = etapas
        flechas = VGroup(*[Arrow(etapas[i].get_right(), etapas[i + 1].get_left(), buff=0.02, color=DIM,
                                 stroke_width=2.5, tip_length=0.12, max_tip_length_to_length_ratio=0.6)
                           for i in range(4)])
        self.flechas = flechas
        self.play(LaggedStart(*[FadeIn(e, shift=RIGHT * 0.1) for e in etapas], lag_ratio=0.15), FadeIn(flechas),
                  run_time=1.2)
        acr = cilindro(C_ACR, w=0.75, h=0.55, label="ACR · tag bloqueado").move_to(np.array([etapas[1].get_x(), -0.55, 0]))
        git = caja("gitops/environments/<ambiente>", C_GIT, w=4.1, h=0.7, size=15, sub="digest + versiones.json")
        git.move_to(np.array([1.25, -0.6, 0]))
        argo = caja("ArgoCD", C_ARGO, w=1.9, h=0.7, size=18, font=SANS).move_to(np.array([5.15, -0.6, 0]))
        aks = VGroup(*[chip(n, C_INT, size=14) for n in ("dev", "staging", "prod")]).arrange(RIGHT, buff=0.15)
        aks_p = panel(aks.width + 0.5, 0.95, color=C_INT, titulo="AKS", color_titulo=C_INT, size=12)
        aks.move_to(aks_p).shift(DOWN * 0.1)
        aks_g = VGroup(aks_p, aks).move_to(np.array([5.15, -2.05, 0]))
        self.play(FadeIn(acr), FadeIn(git), FadeIn(argo), FadeIn(aks_g), run_time=0.6)
        # el digest viaja
        dig = chip("sha256:9f2c…", HL, size=13).move_to(etapas[1].get_bottom() + DOWN * 0.1)
        self.play(FadeIn(dig, scale=0.8), run_time=0.3)
        self.play(dig.animate.next_to(acr[4], LEFT, buff=0.15), run_time=0.6)
        copias = VGroup()
        for i in (2, 3, 4):
            c = dig.copy()
            self.play(c.animate.move_to(etapas[i].get_top() + UP * 0.22), run_time=0.45)
            copias.add(c)
        commits = VGroup(*[flecha(etapas[i].get_bottom(), git.get_top() + RIGHT * (i - 3) * 0.9, color=C_GIT,
                                  punteada=True, grosor=2, punta=0.12) for i in (2, 3, 4)])
        c_t = T("commit del digest", size=12, color=C_GIT).next_to(commits[0], LEFT, buff=0.05)
        pull = flecha(argo.get_left(), git.get_right(), color=C_ARGO, grosor=2.5, punta=0.14)
        pull_t = T("pull", size=12, color=C_ARGO).next_to(pull, UP, buff=0.04)
        sync = flecha(argo.get_bottom(), aks_g.get_top(), color=C_ARGO, grosor=2.5, punta=0.14)
        sync_t = T("sync · prune · selfHeal", size=12, color=C_ARGO).next_to(sync, LEFT, buff=0.08)
        self.play(LaggedStart(*[Create(c) for c in commits], lag_ratio=0.15), FadeIn(c_t), run_time=0.8)
        self.play(GrowArrow(pull), FadeIn(pull_t), run_time=0.5)
        self.play(GrowArrow(sync), FadeIn(sync_t), run_time=0.5)
        lectura = flecha(etapas[4].get_right() + DOWN * 0.3, argo.get_top() + RIGHT * 0.5, color=MUTED,
                         punteada=True, grosor=1.8, punta=0.1)
        nota = viñetas([
            f"El CI {b('nunca')} ejecuta {mono('kubectl')} ni {mono('helm')}: escribe commits y lee ArgoCD\ncon un token de solo lectura ({mono('ci-lector')}).",
            f"Publicar en ACR usa una {b('identidad federada')} con AcrPush: no hay\nsecretos de nube guardados en GitLab.",
            f"Un candidato viejo que termina tarde {b('no pisa')} uno nuevo (ADR-0028).",
        ], size=16, buff=0.16)
        nota.move_to(np.array([-2.6, -2.15, 0]))
        self.play(Create(lectura), LaggedStart(*[FadeIn(n) for n in nota], lag_ratio=0.15), run_time=0.9)
        self.pie("docs/cicd.md §§2 a 6 · ADR-0028 · ADR-0031 · ADR-0033")
        self.fondo = VGroup(acr, git, argo, aks_g, dig, copias, commits, c_t, pull, pull_t, sync, sync_t, lectura, nota)

    # ------------------------------------------------------------------
    def gates(self):
        self.diapo(
            "Los gates cortan de verdad. Primer caso: un servicio rompe sus pruebas. No se publica imagen, y dev, "
            "staging y prod quedan como estaban."
        )
        self.play(FadeOut(self.fondo), FadeOut(self._pie), run_time=0.4)
        self._pie = None
        self.titular("Los gates cortan", "Lo que falla no avanza · evidencias reproducibles en docs/evidencias/")
        etapas, flechas = self.etapas, self.flechas

        def caso(i_falla: int, titulo: str, detalle: str, ev: str):
            x = cruz(s=0.45, ancho=6).move_to(etapas[i_falla][0].get_corner(UR) + np.array([-0.2, -0.2, 0]))
            anims = [etapas[i_falla][0].animate.set_stroke(BAD).set_fill(BAD, opacity=0.12), Create(x)]
            anims += [etapas[j].animate.set_opacity(0.25) for j in range(i_falla + 1, 5)]
            anims += [flechas[j].animate.set_opacity(0.2) for j in range(i_falla, 4)]
            self.play(*anims, run_time=0.7)
            t = VGroup(T(titulo, size=22, color=BAD, weight=BOLD), T(detalle, size=18, color=FG, line_spacing=0.9),
                       M(ev, size=15, color=MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
            t.move_to(np.array([0, -1.25, 0]))
            self.play(FadeIn(t, shift=UP * 0.1), run_time=0.5)
            return x, t

        x1, t1 = caso(1, "CI fallido", "Un unitario roto en un servicio: no hay imagen nueva.\n"
                                       "Dev, staging y prod siguen con los digests anteriores.",
                      "docs/evidencias/ci-fallido.md")

        self.diapo(
            "Segundo caso: la suite de integración falla en staging. El pipeline no ofrece la aprobación a prod: "
            "prod sigue sirviendo la versión anterior, sin que nadie haga nada."
        )
        self.play(FadeOut(x1), FadeOut(t1), *[e.animate.set_opacity(1) for e in etapas],
                  *[f.animate.set_opacity(1) for f in flechas], run_time=0.5)
        etapas[1][0].set_stroke(C_ACR).set_fill(C_ACR, opacity=0.07)
        for e in etapas:
            e[0].set_fill(opacity=0.07)
        x2, t2 = caso(3, "Integración fallida", "Un caso de la suite falla en staging: no se ofrece la aprobación.\n"
                                                "Prod no cambia; staging queda con el candidato para diagnosticar.",
                      "docs/evidencias/integracion-fallida.md")
        self.pie("E06 §5.9 · docs/cicd.md §3 (etapas y gates)")
        self.gates_mob = VGroup(x2, t2)

    # ------------------------------------------------------------------
    def una_imagen(self):
        self.diapo(
            "Una imagen, muchos ambientes. Los tres ambientes usan los mismos manifiestos; cada overlay cambia solo "
            "lo que es del ambiente. Lo que existe solo para probar fallas vive solo en staging, y un validador "
            "lo rechaza en dev y prod."
        )
        self.despejar()
        self.titular("La misma imagen en los tres ambientes", "Cambia la configuración, nunca el artefacto")
        filas = [
            ["", "dev", "staging", "prod"],
            ["imagen", col("mismo digest", OK), col("mismo digest", OK), col("mismo digest", OK)],
            ["puerto, emisor de sesión, callback", "propios", "propios", "propios"],
            ["secretos (Sealed Secrets por namespace)", "propios", "propios", "propios + cliente OAuth propio"],
            ["PostgreSQL, Kafka, disco, gateway", "propios", "propios", "propios"],
            ["interceptor de fallas · duplicador de eventos", col("no", MUTED), col("sí", WARN), col("no", MUTED)],
            ["Job del auxiliar de la suite", col("no", MUTED), col("sí, uno por corrida", WARN), col("no", MUTED)],
            ["sincronización", "automática", "automática", "automática, desde la rama prod"],
        ]
        tb = tabla(filas, [5.2, 2.1, 2.7, 3.5], size=18, pad=0.11)
        tb.next_to(self._titulo, DOWN, buff=0.4).set_x(0)
        self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.05) for f in tb], lag_ratio=0.08), run_time=1.4)
        v = viñetas([
            f"{mono('gitops/validar.py')} falla si dev o prod declaran el interceptor, el duplicador o el auxiliar.",
            "Políticas de red: tráfico solo dentro del namespace, DNS, la entrada al gateway y HTTPS hacia Google.",
        ], size=17, buff=0.16)
        v.to_edge(DOWN, buff=0.72).set_x(0)
        self.play(LaggedStart(*[FadeIn(x) for x in v], lag_ratio=0.2), run_time=0.6)
        self.pie("ADR-0024 · ADR-0031 · ADR-0048 · ADR-0057 · docs/cicd.md §8")

    # ------------------------------------------------------------------
    def prod_y_rollback(self):
        self.diapo(
            "Prod lee una rama propia, prod, que solo escribe el bot de la promoción aprobada. Publica exactamente el "
            "árbol que staging verificó durante la suite. Un merge a main no llega a prod por sí solo."
        )
        self.despejar()
        self.titular("Prod en su rama, rollback por Git", "ADR-0063 · la rama prod solo la escribe la promoción aprobada")
        y_main, y_prod = 0.95, -0.55
        l_main = T("main", size=16, color=MUTED, weight=BOLD).move_to(np.array([-6.2, y_main, 0]))
        l_prod = T("prod", size=16, color=C_GIT, weight=BOLD).move_to(np.array([-6.2, y_prod, 0]))
        xs = [-5.2, -3.9, -2.6, -1.3, 0.0, 1.3, 2.6]
        nodos_main = VGroup(*[Dot(np.array([x, y_main, 0]), radius=0.12, color=MUTED) for x in xs])
        linea_main = Line(np.array([xs[0], y_main, 0]), np.array([xs[-1], y_main, 0]), stroke_color=DIM, stroke_width=3)
        etiquetas = ["merge", "staging ✓", "merge", "merge", "staging ✓", "merge", ""]
        ets = VGroup(*[T(e, size=12, color=OK if "✓" in e else MUTED).next_to(n, UP, buff=0.1)
                       for e, n in zip(etiquetas, nodos_main) if e])
        self.play(FadeIn(l_main), Create(linea_main), FadeIn(nodos_main), FadeIn(ets), run_time=0.8)
        p1 = Dot(np.array([-3.4, y_prod, 0]), radius=0.13, color=C_GIT)
        p2 = Dot(np.array([0.5, y_prod, 0]), radius=0.13, color=C_GIT)
        linea_prod = Line(np.array([-5.2, y_prod, 0]), np.array([3.6, y_prod, 0]), stroke_color=C_GIT, stroke_width=3)
        a1 = flecha(nodos_main[1].get_center(), p1.get_center(), color=C_GIT, punteada=True, grosor=2, punta=0.12, buff=0.16)
        a2 = flecha(nodos_main[4].get_center(), p2.get_center(), color=C_GIT, punteada=True, grosor=2, punta=0.12, buff=0.16)
        ap1 = chip("aprobada por otra persona", WARN, size=12, font=SANS).next_to(p1, DOWN, buff=0.15)
        ap2 = chip("aprobada por otra persona", WARN, size=12, font=SANS).next_to(p2, DOWN, buff=0.15)
        self.play(FadeIn(l_prod), Create(linea_prod), run_time=0.5)
        self.play(Create(a1), FadeIn(p1, scale=1.4), FadeIn(ap1), run_time=0.6)
        self.play(Create(a2), FadeIn(p2, scale=1.4), FadeIn(ap2), run_time=0.6)
        argo = caja("album-prod", C_ARGO, w=2.2, h=0.6, size=15).move_to(np.array([5.4, y_prod, 0]))
        lee = flecha(argo.get_left(), np.array([3.7, y_prod, 0]), color=C_ARGO, grosor=2.5, punta=0.13)
        self.play(FadeIn(argo), GrowArrow(lee), run_time=0.5)

        self.diapo(
            "Rollback: el job manual revertir-prod, con la misma aprobación. El bot publica en la rama prod el árbol "
            "anterior a la última publicación, y ArgoCD lo aplica solo. Correrlo otra vez deshace el rollback. "
            "Y si alguien cambia el cluster a mano, selfHeal lo vuelve al estado de Git."
        )
        p3 = Dot(np.array([2.6, y_prod, 0]), radius=0.13, color=WARN)
        rb = chip("revertir-prod: publica el árbol anterior", WARN, size=13, font=SANS).next_to(p3, UP, buff=0.18)
        self.play(FadeIn(p3, scale=1.4), FadeIn(rb), run_time=0.5)
        copia_arbol = p1.copy().set_color(WARN)
        self.play(Indicate(p1, color=WARN), run_time=0.5)
        self.play(copia_arbol.animate(path_arc=-PI / 2.5).move_to(p3), run_time=0.9)
        self.play(FadeOut(copia_arbol), Flash(p3, color=WARN), run_time=0.4)
        hechos = viñetas([
            f"{b('Rollback')}: un commit nuevo con el árbol anterior; nadie ejecuta {mono('kubectl')}.",
            f"{b('Deriva')}: un cambio manual en el cluster lo revierte {mono('selfHeal')} y queda registrado en ArgoCD.",
            f"{b('Secretos del pipeline')}: {mono('PROD_GITOPS_TOKEN')} vive solo en el environment protegido de prod.",
        ], size=17, buff=0.18)
        hechos.to_edge(DOWN, buff=0.72).set_x(0)
        self.play(LaggedStart(*[FadeIn(h) for h in hechos], lag_ratio=0.2), run_time=0.9)
        self.pie("ADR-0063 · docs/cicd.md §7 · docs/evidencias/rollback.md y deriva.md")

    # ------------------------------------------------------------------
    def cue_demo(self):
        filas = [
            ["Paso", "Qué se muestra", "Evidencia de respaldo"],
            ["13", "un cambio que llega a prod: pipeline verde, suite de staging e invariante", "corrida-completa.md · JUnit"],
            ["13", "un gate que cortó: CI fallido o integración fallida, y prod sin cambios", "ci-fallido.md · integracion-fallida.md"],
            ["13", "rollback de prod con revertir-prod, y vuelta adelante", "rollback.md"],
            ["13", "deriva: un cambio manual revertido por selfHeal", "deriva.md"],
        ]
        self.demo("CI/CD: es condición previa; no suma puntos, pero sin esto no hay defensa.", filas, [1.0, 7.6, 4.6],
                  "GitLab · ArgoCD (solo lectura) · AKS",
                  nota="Antes de la defensa: verificar que prod esté Synced/Healthy con los digests que pasó staging, "
                       "y regenerar las evidencias con los seis servicios reales.",
                  notas="Mostrar ArgoCD y GitLab. Seguir guion.md, bloque CI/CD.")
