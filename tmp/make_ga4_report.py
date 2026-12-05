from pathlib import Path

OUT = Path(r"C:\Users\josea\Documents\GitHub\proyectochasqui\output\pdf\Informe_GA4_Chasqui_Aventura_90_dias.pdf")
OUT.parent.mkdir(parents=True, exist_ok=True)

W, H = 595, 842
NAVY = (0.055, 0.12, 0.22)
BLUE = (0.08, 0.42, 0.58)
TEAL = (0.04, 0.57, 0.49)
INK = (0.13, 0.18, 0.23)
MUTED = (0.39, 0.45, 0.51)
PALE = (0.94, 0.96, 0.97)
LINE = (0.84, 0.88, 0.90)
WHITE = (1, 1, 1)
LIGHT_TEAL = (0.88, 0.96, 0.94)

def color(c):
    return " ".join(f"{v:.3f}" for v in c)

def txt(x, y, s, text, bold=False, col=INK):
    font = "F2" if bold else "F1"
    raw = text.encode("cp1252", "replace")
    return f"{color(col)} rg BT /{font} {s} Tf 1 0 0 1 {x} {y} Tm <{raw.hex()}> Tj ET"

def rect(x, y, w, h, fill, stroke=None, sw=1):
    if stroke:
        return f"{color(fill)} rg {color(stroke)} RG {sw} w {x} {y} {w} {h} re B"
    return f"{color(fill)} rg {x} {y} {w} {h} re f"

def line(x1, y1, x2, y2, col=LINE, sw=0.7):
    return f"{color(col)} RG {sw} w {x1} {y1} m {x2} {y2} l S"

pages = []

# Page 1
c = []
c.append(rect(0, 728, W, 114, NAVY))
c.append(rect(42, 798, 34, 4, TEAL))
c.append(txt(42, 768, 24, "Informe de analítica digital", True, WHITE))
c.append(txt(42, 746, 11, "Chasqui Aventura | Google Analytics 4", False, (0.83,0.90,0.95)))
c.append(txt(42, 710, 9, "PERÍODO ANALIZADO", True, TEAL))
c.append(txt(42, 690, 13, "26 de agosto - 23 de noviembre de 2026", True, INK))
c.append(txt(42, 669, 9, "Propiedad: Chasqui Aventura - Sitio web | Informe panorámico | Sin comparación de período", False, MUTED))
c.append(txt(42, 635, 15, "Resumen ejecutivo", True, NAVY))
c.append(txt(42, 616, 9, "El sitio registró 101 usuarios activos. La búsqueda orgánica de Google fue la principal fuente", False, INK))
c.append(txt(42, 602, 9, "visible; ChatGPT ya aportó sesiones identificables. La muestra es pequeña, por lo que conviene", False, INK))
c.append(txt(42, 588, 9, "priorizar medición consistente y acciones de contacto antes de sacar conclusiones de negocio.", False, INK))

# KPI cards
cards = [
    ("USUARIOS ACTIVOS", "101"),
    ("USUARIOS NUEVOS", "101"),
    ("INTERACCIÓN / USUARIO", "1 min 12 s"),
    ("EVENTOS", "~1,2 mil"),
]
x0, gap, cw, cy, ch = 42, 9, 121, 482, 84
for i, (lab, val) in enumerate(cards):
    x = x0 + i * (cw + gap)
    c.append(rect(x, cy, cw, ch, PALE, LINE, 0.6))
    c.append(txt(x+10, cy+60, 7.1, lab, True, MUTED))
    c.append(txt(x+10, cy+27, 19 if i != 2 else 14, val, True, NAVY))
c.append(txt(42, 451, 8.5, "GA4 también muestra 8 eventos clave en la propiedad durante el período.", False, MUTED))

# acquisition chart
c.append(txt(42, 420, 15, "Fuentes de adquisición destacadas", True, NAVY))
c.append(txt(42, 403, 8, "Sesiones por fuente / medio; valores visibles en el informe panorámico.", False, MUTED))
sources = [
    ("google / organic", 75),
    ("(direct) / (none)", 47),
    ("ig / social", 12),
    ("tagassistant.google.com / referral", 6),
    ("chatgpt.com / ai-assistant", 5),
    ("chipicaweb.com / referral", 5),
    ("m.facebook.com / referral", 2),
]
base_y = 375
for i, (label, val) in enumerate(sources):
    y = base_y - i * 25
    c.append(txt(42, y+4, 7.2, label, False, INK))
    bw = 220 * val / 75
    c.append(rect(245, y, bw, 12, TEAL if "chatgpt" in label else BLUE))
    c.append(txt(474, y+2, 8.2, str(val), True, NAVY))
c.append(line(42, 197, 553, 197, LINE, 0.8))

# AI panel
c.append(rect(42, 118, 511, 62, LIGHT_TEAL))
c.append(txt(56, 157, 9, "TRÁFICO DE IA IDENTIFICABLE", True, TEAL))
c.append(txt(56, 137, 10, "ChatGPT: 5 sesiones y 4 usuarios activos atribuidos como chatgpt.com / ai-assistant.", True, INK))
c.append(txt(56, 122, 8, "El grupo personalizado «Tráfico de asistentes de IA» quedó creado en GA4 el 24 nov 2026.", False, MUTED))
c.append(txt(42, 79, 8, "Lectura: los informes solo atribuyen visitas a asistentes cuando se conserva la fuente de referencia.", False, MUTED))
c.append(txt(42, 66, 8, "Parte del tráfico puede aparecer como Directo; Google Tag Assistant no se atribuye aquí a Gemini.", False, MUTED))
c.append(txt(42, 30, 7.5, "Fuente: Google Analytics 4, propiedad Chasqui Aventura - Sitio web. Métricas tal como aparecen en pantalla.", False, MUTED))
c.append(txt(520, 30, 7.5, "1 / 2", False, MUTED))
pages.append("\n".join(c))

# Page 2
c = []
c.append(rect(0, 764, W, 78, NAVY))
c.append(txt(42, 805, 20, "Hallazgos y recomendaciones", True, WHITE))
c.append(txt(42, 782, 9, "Páginas, calidad de interacción y próximos pasos", False, (0.83,0.90,0.95)))

c.append(txt(42, 735, 13, "Páginas principales", True, NAVY))
c.append(txt(42, 718, 8, "Títulos abreviados; datos de las filas visibles en el panel de Analytics.", False, MUTED))
# table
c.append(rect(42, 687, 511, 20, PALE))
c.append(txt(49, 694, 7.4, "PÁGINA", True, MUTED))
c.append(txt(350, 694, 7.4, "VISTAS", True, MUTED))
c.append(txt(408, 694, 7.4, "USUARIOS", True, MUTED))
c.append(txt(484, 694, 7.4, "REBOTE", True, MUTED))
rows = [
    ("Inicio - trekking, ascensos y expediciones", "76", "41", "22,4%"),
    ("Ascenso al Payún Liso", "38", "15", "10,5%"),
    ("Trekking al Avión de los Uruguayos", "28", "9", "6,3%"),
    ("Trekking y expediciones en Mendoza y San Rafael", "25", "15", "10,5%"),
    ("Trekking en San Rafael - salidas por el día", "21", "7", "10,0%"),
    ("Ascenso al Cerro El Plata", "17", "6", "12,5%"),
    ("Trekking y ascensos en varias provincias", "14", "10", "0,0%"),
]
y = 662
for i, row in enumerate(rows):
    if i % 2 == 0:
        c.append(rect(42, y-5, 511, 23, (0.985,0.990,0.992)))
    c.append(txt(49, y+3, 7.4, row[0], False, INK))
    c.append(txt(357, y+3, 8, row[1], True, INK))
    c.append(txt(418, y+3, 8, row[2], False, INK))
    c.append(txt(490, y+3, 8, row[3], False, INK))
    y -= 24
    c.append(line(42, y+1, 553, y+1, LINE, 0.4))

# findings
c.append(txt(42, 480, 13, "Conclusiones", True, NAVY))
findings = [
    ("1. Google orgánico lidera", "75 sesiones; es la fuente más importante de las que se muestran. Conviene fortalecer SEO de páginas de excursiones."),
    ("2. Directo también pesa", "47 sesiones; puede incluir visitas directas reales y enlaces sin etiquetar. Añadir UTM a campañas, redes y WhatsApp."),
    ("3. Hay señales de tráfico de IA", "ChatGPT aparece con 5 sesiones y 4 usuarios activos. El grupo personalizado permite observar mejor nuevas fuentes identificables."),
    ("4. La portada concentra interés", "76 vistas, la cifra más alta de las páginas mostradas; su rebote (22,4%) es el mayor de esta lista. Revisar CTA y contacto."),
    ("5. Eventos clave: verificar", "GA4 registró 8. Confirmar que sean acciones útiles: clic en WhatsApp, envío de formulario, consulta o reserva."),
]
fy = 457
for title, body in findings:
    c.append(txt(42, fy, 8.8, title, True, TEAL))
    c.append(txt(42, fy-13, 8.1, body, False, INK))
    fy -= 43

# caveat panel
c.append(rect(42, 111, 511, 60, PALE))
c.append(txt(55, 151, 8.5, "ALCANCE Y LÍMITES", True, NAVY))
c.append(txt(55, 136, 7.6, "El informe usa el período de 90 días del panel, sin comparación interanual ni exportación completa.", False, INK))
c.append(txt(55, 123, 7.6, "Las tablas muestran filas principales; rebote y eventos dependen de la configuración de GA4.", False, INK))
c.append(txt(42, 77, 8.4, "Próximo paso recomendado: revisar eventos clave y etiquetar campañas con UTM para mejorar atribución.", True, NAVY))
c.append(txt(42, 30, 7.5, "Preparado el 24 nov 2026 | Google Analytics 4", False, MUTED))
c.append(txt(520, 30, 7.5, "2 / 2", False, MUTED))
pages.append("\n".join(c))

# Minimal PDF writer, A4, Helvetica with WinAnsi encoding.
objects = []
def add(obj):
    objects.append(obj if isinstance(obj, bytes) else obj.encode("latin-1"))
    return len(objects)

font1 = add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
font2 = add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")
page_ids = []
for content in pages:
    stream = content.encode("ascii")
    cont_id = add(b"<< /Length " + str(len(stream)).encode() + b" >>\nstream\n" + stream + b"\nendstream")
    page_id = add(f"<< /Type /Page /Parent PAGES 0 R /MediaBox [0 0 {W} {H}] /Resources << /Font << /F1 {font1} 0 R /F2 {font2} 0 R >> >> /Contents {cont_id} 0 R >>".encode())
    page_ids.append(page_id)
pages_id = add(("<< /Type /Pages /Kids [" + " ".join(f"{p} 0 R" for p in page_ids) + f"] /Count {len(page_ids)} >>").encode())
catalog_id = add(f"<< /Type /Catalog /Pages {pages_id} 0 R >>".encode())
# Patch page parent references after pages object id is known
for p in page_ids:
    objects[p-1] = objects[p-1].replace(b"/Parent PAGES 0 R", f"/Parent {pages_id} 0 R".encode())
info_id = add(b"<< /Title (Informe GA4 - Chasqui Aventura) /Author (OpenAI) /Subject (Resumen de analitica web) >>")
pdf = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
offsets = [0]
for i, obj in enumerate(objects, start=1):
    offsets.append(len(pdf))
    pdf.extend(f"{i} 0 obj\n".encode())
    pdf.extend(obj)
    pdf.extend(b"\nendobj\n")
xref = len(pdf)
pdf.extend(f"xref\n0 {len(objects)+1}\n0000000000 65535 f \n".encode())
for off in offsets[1:]:
    pdf.extend(f"{off:010d} 00000 n \n".encode())
pdf.extend(f"trailer\n<< /Size {len(objects)+1} /Root {catalog_id} 0 R /Info {info_id} 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode())
OUT.write_bytes(pdf)
print(str(OUT))
print(f"size={OUT.stat().st_size}")
