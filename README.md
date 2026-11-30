# Portafolio digital · Diseño de Circuitos

**Universidad Nacional de Loja** · Carrera de Computación · 2.º ciclo A · Grupo 8  
**Estudiante:** Matías Joel Ortega Correa · **Docente:** Ing. Luis Darío Sinche Cueva  
**Período:** septiembre 2026 – marzo 2027

Portafolio de la **Unidad 1 — Análisis de lógica combinacional con diseño clásico**, organizado en páginas independientes para que la navegación sea más clara desde GitHub y GitHub Pages.

## 🌐 Ver el portafolio

[**Abrir el sitio publicado**](https://matiasoc10.github.io/PortafolioDigitalDise-oCircuitos/)

## 📚 Contenido por semanas

| Semana | Tema | Acceso |
|---|---|---|
| 1 | Sistemas numéricos, códigos y compuertas lógicas | [Abrir semana 1](semanas/semana-01.html) |
| 2 | Álgebra de Boole y formas canónicas | [Abrir semana 2](semanas/semana-02.html) |
| 3 | Mapas de Karnaugh y universalidad NAND/NOR | [Abrir semana 3](semanas/semana-03.html) |
| 4 | Bloques combinacionales aritméticos | [Abrir semana 4](semanas/semana-04.html) |
| 5 | Selección y codificación de datos | [Abrir semana 5](semanas/semana-05.html) |
| 6 | Consolidación de la unidad | [Abrir semana 6](semanas/semana-06.html) |

También se incluye el [material de repaso y cierre](cierre.html), con ejercicios, registro de dudas, declaración de uso de IA y referencias.

## 🗂️ Estructura

```text
.
├── index.html
├── cierre.html
├── semanas/
│   ├── semana-01.html
│   ├── semana-02.html
│   ├── semana-03.html
│   ├── semana-04.html
│   ├── semana-05.html
│   └── semana-06.html
├── img/
│   └── esquemas SVG
├── scripts/
│   └── generar_figuras.py
└── README.md
```

## 🧪 Verificación de figuras

Las expresiones simplificadas se contrastan con sus tablas de verdad mediante el script del proyecto:

```bash
pip install schemdraw pyparsing
python scripts/generar_figuras.py
```

## 📝 Actualización sugerida

**Commit:** `Semana 6 completada y diseño del portafolio mejorado`

Este paquete contiene los cambios preparados localmente. Para que el commit aparezca en el historial de GitHub, hay que subir los archivos al repositorio y registrar ese mensaje al confirmar los cambios.
