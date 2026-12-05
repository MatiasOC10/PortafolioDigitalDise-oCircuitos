# Cuaderno de Síntesis — Diseño de Circuitos

**Universidad Nacional de Loja** · Carrera de Computación · 2.º ciclo A · Grupo 8
**Estudiante:** Matías Joel Ortega Correa · **Docente:** Ing. Luis Darío Sinche Cueva
**Período:** septiembre 2026 – marzo 2027

> Unidad 1 — *Análisis de lógica combinacional con diseño clásico* (semanas 1 a 5).
> Unidad 2 — *Análisis de la lógica secuencial con diseño clásico* (en curso: semana 7).

🔗 **Ver el cuaderno:** `https://<tu-usuario>.github.io/<nombre-del-repo>/`

## Contenido

| Semana | Tema | Circuito resuelto |
|---|---|---|
| 1 | Sistemas numéricos, códigos (BCD, Gray, ASCII) y compuertas | Conversiones, complemento a 2, tabla de las 7 compuertas |
| 2 | Álgebra de Boole y formas canónicas | Alarma de 3 sensores: canónica vs. simplificada |
| 3 | Mapas de Karnaugh, condiciones indiferentes, universalidad NAND/NOR | Función de 4 variables con *don't cares* solo con NAND |
| 4 | Semisumador, sumador completo, sumador paralelo, resta en C2, comparador | Sumador completo, sumador/restador de 4 bits |
| 5 | MUX, DEMUX, codificador, decodificador, display de 7 segmentos | Función con MUX 8:1 y 4:1, segmento *a* del BCD→7 seg |
| **7** (U2) | Latches SR y D, señal de reloj, 555 astable, diagramas de tiempo | Reloj de ≈ 1 Hz con 555, diagramas de tiempo de los latch S̄R̄ y D |

Incluye también **ejercicios de repaso**, el **registro de dudas pendientes** y la **declaración de uso de IA**.

## Estructura del repositorio

```
├── index.html                 # El cuaderno (página de GitHub Pages)
├── img/                       # Esquemas y mapas de Karnaugh (SVG)
├── scripts/
│   ├── generar_figuras.py     # Unidad 1: genera los SVG y verifica cada simplificación
│   └── figuras_u2.py          # Unidad 2: simula los latches y dibuja los diagramas de tiempo
├── .nojekyll
└── README.md
```

## Verificación

Cada expresión simplificada se comprueba por fuerza bruta contra su tabla de verdad:

```bash
pip install schemdraw pyparsing
python scripts/generar_figuras.py   # -> Todas las verificaciones pasaron.
python scripts/figuras_u2.py        # -> Simulaciones de latches verificadas.
```

## Publicar con GitHub Pages

1. Sube el contenido de esta carpeta a un repositorio nuevo.
2. Ve a **Settings → Pages**.
3. En *Source* elige **Deploy from a branch**, rama `main`, carpeta `/ (root)` y pulsa **Save**.
4. Después de uno o dos minutos el cuaderno queda publicado en `https://<tu-usuario>.github.io/<nombre-del-repo>/`.
