"""
Figuras de la Unidad 2 (semana 7): latches y diagramas de tiempo.
Los diagramas de tiempo se SIMULAN (no se dibujan a mano): las salidas
se calculan a partir de las entradas con las ecuaciones de cada latch.

Uso:  pip install schemdraw
      python scripts/figuras_u2.py
"""
import os

import schemdraw
import schemdraw.logic as logic
import schemdraw.elements as elm

schemdraw.use('svg')
OUT = os.path.join(os.path.dirname(__file__), '..', 'img')
os.makedirs(OUT, exist_ok=True)


# ------------------------------------------------------------ simulación
def latch_nand(sn, rn, q0=0):
    """Latch S'R' con NAND (entradas activas en bajo). Devuelve listas Q, Q'."""
    q, Q, QN = q0, [], []
    for s, r in zip(sn, rn):
        if s == 0 and r == 0:          # prohibido: ambas salidas en 1
            Q.append(1); QN.append(1); q = None; continue
        if s == 0:
            q = 1
        elif r == 0:
            q = 0
        elif q is None:                # salir de 00 directo a 11 sería indeterminado
            raise ValueError('secuencia indeterminada')
        Q.append(q); QN.append(1 - q)
    return Q, QN


def latch_d(en, d, q0=0):
    q, Q = q0, []
    for e, x in zip(en, d):
        if e:
            q = x
        Q.append(q)
    return Q


# Secuencia del ejemplo resuelto (APE 06 usa el latch S'R' con 74LS00)
SN = [1, 0, 1, 1, 1, 0, 0, 1, 1]
RN = [1, 1, 1, 0, 1, 1, 0, 0, 1]
Q, QN = latch_nand(SN, RN)
assert Q == [0, 1, 1, 0, 0, 1, 1, 0, 0] and QN == [1, 0, 0, 1, 1, 0, 1, 1, 1]

EN = [0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1]
D = [0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 0, 1, 0, 0]
QD = latch_d(EN, D)
assert QD == [0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 0]
print('Simulaciones de latches verificadas.')


# ------------------------------------------------------------ diagramas de tiempo
def timing(signals, name, step=56, labels=None, shade=None, shade_label="", ox=70):
    """signals: lista de (nombre, valores, color). shade: índices a resaltar."""
    n = len(signals[0][1])
    rowh, hi = 52, 26
    W = ox + step * n + 20
    H = 30 + rowh * len(signals) + 10
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'font-family="Helvetica, Arial, sans-serif">']
    if shade:
        for i in shade:
            o.append(f'<rect x="{ox+step*i}" y="22" width="{step}" height="{H-30}" fill="#c0392b" fill-opacity="0.10"/>')
        x = ox + step * shade[0] + step / 2
        o.append(f'<text x="{x}" y="{H-4}" font-size="11" text-anchor="middle" fill="#c0392b">{shade_label}</text>')
    for i in range(n + 1):
        o.append(f'<line x1="{ox+step*i}" y1="22" x2="{ox+step*i}" y2="{H-14}" stroke="#d9dee7" stroke-dasharray="3,3"/>')
    for i in range(n):
        lab = labels[i] if labels else f't{i}'
        o.append(f'<text x="{ox+step*i+step/2}" y="15" font-size="11" text-anchor="middle" fill="#5b6575">{lab}</text>')
    for k, (nombre, vals, color) in enumerate(signals):
        base = 30 + rowh * k + hi + 6
        dec = ' text-decoration="overline"' if nombre.endswith('\u0304') else ''
        nombre = nombre.replace('\u0304', '')
        o.append(f'<text x="{ox-12}" y="{base-8}" font-size="15" font-weight="bold" text-anchor="end"{dec}>{nombre}</text>')
        pts = []
        for i, v in enumerate(vals):
            y = base - hi * v
            x0, x1 = ox + step * i, ox + step * (i + 1)
            if pts and pts[-1][1] != y:
                pts.append((x0, y))
            pts.append((x0, y)); pts.append((x1, y))
        path = ' '.join(f'{x},{y}' for x, y in pts)
        o.append(f'<polyline points="{path}" fill="none" stroke="{color}" stroke-width="2.4"/>')
    o.append('</svg>')
    open(os.path.join(OUT, name + '.svg'), 'w').write('\n'.join(o))


AZ, RJ, VD, NG = '#1f5fbf', '#c0392b', '#2e8b57', '#1d2430'
timing([('S̄', SN, AZ), ('R̄', RN, RJ), ('Q', Q, NG), ('Q̄', QN, VD)], 's7_timing_sr',
       shade=[6], shade_label='prohibido')
timing([('EN', EN, AZ), ('D', D, RJ), ('Q', QD, NG)], 's7_timing_d', step=40)

# Señal de reloj: ciclo de trabajo
timing([('CLK 50 %', [1, 1, 0, 0] * 4, AZ), ('CLK 25 %', [1, 0, 0, 0] * 4, RJ)], 's7_clk_duty', step=36, ox=110,
       labels=[''] * 16)


# ------------------------------------------------------------ esquemas de latches
def latch(gate_cls, top_in, bot_in, name, en=False):
    with schemdraw.Drawing(file=os.path.join(OUT, name + '.svg'), show=False) as d:
        d.config(fontsize=14, unit=1.6)
        g1 = d.add(gate_cls(leadin=0.4).at((0, 0)).anchor('in1'))
        g2 = d.add(gate_cls(leadin=0.4).at((0, -3.0)).anchor('in1'))
        # entradas externas
        if en:
            for g, lab, y in ((g1, top_in, g1.in1), (g2, bot_in, g2.in2)):
                pass
        d.add(elm.Line().at(g1.in1).left(1.6).label(top_in, 'left'))
        d.add(elm.Line().at(g2.in2).left(1.6).label(bot_in, 'left'))
        # salidas
        d.add(elm.Line().at(g1.out).right(1.4).label('Q', 'right'))
        d.add(elm.Line().at(g2.out).right(1.4).label('Q̄', 'right'))
        # realimentación cruzada
        x_out = g1.out[0] + 0.5
        x_in = g1.in1[0] - 0.6
        d.add(elm.Dot().at((x_out, g1.out[1])))
        d.add(elm.Dot().at((x_out, g2.out[1])))
        d.add(elm.Line().at((x_out, g1.out[1])).to((x_out, g1.out[1] - 0.9)))
        d.add(elm.Line().at((x_out, g1.out[1] - 0.9)).to((x_in, g2.in1[1] + 0.9)))
        d.add(elm.Line().at((x_in, g2.in1[1] + 0.9)).to((x_in, g2.in1[1])))
        d.add(elm.Line().at((x_in, g2.in1[1])).to(g2.in1))
        d.add(elm.Line().at((x_out, g2.out[1])).to((x_out, g2.out[1] + 0.9)))
        d.add(elm.Line().at((x_out, g2.out[1] + 0.9)).to((x_in, g1.in2[1] - 0.9)))
        d.add(elm.Line().at((x_in, g1.in2[1] - 0.9)).to((x_in, g1.in2[1])))
        d.add(elm.Line().at((x_in, g1.in2[1])).to(g1.in2))


latch(logic.Nor, 'R', 'S', 's7_latch_nor')
latch(logic.Nand, 'S̄', 'R̄', 's7_latch_nand')

# Latch D con 4 NAND (74LS00): dos NAND de entrada + latch S'R'
with schemdraw.Drawing(file=os.path.join(OUT, 's7_latch_d.svg'), show=False) as d:
    d.config(fontsize=14, unit=1.6)
    a = d.add(logic.Nand(leadin=0.4).at((0, 0)).anchor('in1'))
    b = d.add(logic.Nand(leadin=0.4).at((0, -3.0)).anchor('in1'))
    g1 = d.add(logic.Nand(leadin=0.4).at((a.out[0] + 1.2, a.out[1])).anchor('in1'))
    g2 = d.add(logic.Nand(leadin=0.4).at((b.out[0] + 1.2, b.out[1] - (g1.in2[1] - g1.in1[1]))).anchor('in1'))
    d.add(elm.Line().at(a.out).to(g1.in1))
    d.add(elm.Line().at(b.out).to(g2.in2))
    d.add(elm.Line().at(g1.out).right(1.2).label('Q', 'right'))
    d.add(elm.Line().at(g2.out).right(1.2).label('Q̄', 'right'))
    # D y EN
    xD = a.in1[0] - 3.6
    d.add(elm.Line().at(a.in1).to((xD, a.in1[1])).label('D', 'left'))
    xE = a.in1[0] - 0.5
    yE = (a.in2[1] + b.in1[1]) / 2
    d.add(elm.Line().at((xD, yE)).to((xE, yE)).label('EN', 'left'))
    d.add(elm.Dot().at((xE, yE)))
    d.add(elm.Line().at((xE, yE)).to((xE, a.in2[1]))); d.add(elm.Line().at((xE, a.in2[1])).to(a.in2))
    d.add(elm.Line().at((xE, yE)).to((xE, b.in1[1]))); d.add(elm.Line().at((xE, b.in1[1])).to(b.in1))
    # inversor de D hacia b.in2
    inv = d.add(logic.Not(leadin=0.15, leadout=0.15).at(b.in2).anchor('out'))
    xN = inv.in1[0] - 0.35
    d.add(elm.Dot().at((xN, a.in1[1])))
    d.add(elm.Line().at((xN, a.in1[1])).to((xN, inv.in1[1])))
    d.add(elm.Line().at((xN, inv.in1[1])).to(inv.in1))
    # realimentación
    x_out = g1.out[0] + 0.5
    x_in = g1.in1[0] - 0.45
    d.add(elm.Dot().at((x_out, g1.out[1]))); d.add(elm.Dot().at((x_out, g2.out[1])))
    d.add(elm.Line().at((x_out, g1.out[1])).to((x_out, g1.out[1] - 0.9)))
    d.add(elm.Line().at((x_out, g1.out[1] - 0.9)).to((x_in, g2.in1[1] + 0.9)))
    d.add(elm.Line().at((x_in, g2.in1[1] + 0.9)).to((x_in, g2.in1[1])))
    d.add(elm.Line().at((x_in, g2.in1[1])).to(g2.in1))
    d.add(elm.Line().at((x_out, g2.out[1])).to((x_out, g2.out[1] + 0.9)))
    d.add(elm.Line().at((x_out, g2.out[1] + 0.9)).to((x_in, g1.in2[1] - 0.9)))
    d.add(elm.Line().at((x_in, g1.in2[1] - 0.9)).to((x_in, g1.in2[1])))
    d.add(elm.Line().at((x_in, g1.in2[1])).to(g1.in2))

print('Figuras de la Unidad 2 generadas en', os.path.abspath(OUT))
