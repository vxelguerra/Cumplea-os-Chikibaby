import base64
import io
import random
from pathlib import Path

import streamlit as st
from PIL import Image, ImageDraw, ImageOps

# ---------- CONFIGURA ESTO ----------
NOMBRE = "chikibaby"
CARPETA_FOTOS = Path("fotos")  # fotos y videos, junto a este archivo
CARPETAS_STICKERS = [Path("stickers"), Path("imagenes")]  # carpetas con stickers (png, jpg, jfif, svg, webp, gif)
HEADER = Path("header.png")  # opcional: imagen grande para el encabezado
FRASES = [
    "Eres lo más importante para mí",
    "Contigo todo es mejor",
    "Me encanta cómo te ríes",
    "Gracias por estar siempre",
    "Eres mi lugar favorito",
    "Cada día contigo vale la pena",
    "Te amo más de lo que te cuento",
    "Mi persona favorita en el mundo",
    "Mi hija en el Among Us",
    "Mi mejor apañe y compañía",
    "Chikibaby lokotrona esquizofrénica, pero la mía",
    "Mi lokotrona favorita",
    "Eres la única esquizofrénica con la que me quedo",
    "Aunque seas la impostora, igual eres mi tripulante favorita",
    "Contigo hasta el plan más fome se pasa bien",
    "Contigo hasta el taco se pasa volando",
    "Mi chikibaby, mi lokotrona, mi todo",
    "Nadie me aguanta como tú, y yo no aguanto a nadie como a ti",
    "Mi compañera de todas las weas, buenas y malas",
    "Eres mi personaje favorito de todo el universo",
    "Más linda que todos los peluches juntos",
    "Mi polola favorita del mundo mundial",
    "Estoy caleta enamorado de ti",
    "Eres lo más bacán que me ha pasado",
]
# Frases que salen dentro de los globos
FRASES_GLOBOS = [
    "Pero te amo",
    "Te amo",
    "Pero te amo igual",
    "Te amo caleta",
    "Eres mi todo",
    "Mi chikibaby",
    "Mi lokotrona",
    "Te quiero harto",
    "Feliz cumple",
    "Eres lo mejor",
    "Pero cómo te amo",
]
MENSAJE_FINAL = "Feliz cumpleaños, chikibaby lokotrona. Eres lo mejor que me ha pasado."
# ------------------------------------

st.set_page_config(page_title=f"Feliz cumpleaños {NOMBRE}", page_icon="🎀", layout="centered")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Pacifico&family=Quicksand:wght@500;700&display=swap');

    #MainMenu, footer, header { visibility: hidden; }
    .stApp {
        background: linear-gradient(160deg, #ffd1e3 0%, #ffe9f3 30%, #e6d9ff 65%, #c9e8ff 100%);
        background-attachment: fixed;
    }
    html, body, [class*="css"] { font-family: 'Quicksand', sans-serif; }

    .titulo {
        text-align: center; font-family: 'Pacifico', cursive; font-size: 2.8rem; line-height: 1.2;
        margin-top: 0.5rem;
        background: linear-gradient(90deg, #ff6fa5, #9a8cff, #5ec0ff);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    }
    .sub { text-align: center; font-size: 1.25rem; font-weight: 700; color: #8a63d2; margin-bottom: 1.2rem; }
    .deco { text-align: center; font-size: 1.6rem; letter-spacing: 0.4rem; margin: 0.5rem 0 1rem; }

    /* collage */
    .collage { column-count: 2; column-gap: 14px; margin: 1.5rem 0 2rem; }
    .polaroid {
        break-inside: avoid; margin: 0 0 16px; background: #fff; padding: 8px 8px 12px;
        border-radius: 14px; box-shadow: 0 8px 20px rgba(255, 111, 165, 0.28);
        transform: rotate(var(--rot));
    }
    .polaroid img { width: 100%; display: block; border-radius: 8px; }
    .polaroid figcaption {
        text-align: center; font-weight: 700; font-size: 0.95rem; color: #e0558c;
        margin-top: 8px; line-height: 1.25;
    }

    [data-testid="stVideo"] video {
        border: 10px solid #fff; border-radius: 24px; box-shadow: 0 8px 22px rgba(255, 111, 165, 0.30);
    }
    .frase { text-align: center; font-size: 1.3rem; font-weight: 700; color: #e0558c; margin: 0.6rem 0 2.2rem; }
    .final {
        text-align: center; font-family: 'Pacifico', cursive; font-size: 1.7rem; color: #e0558c;
        background: rgba(255, 255, 255, 0.8); border: 3px dashed #9a8cff; border-radius: 26px;
        padding: 1.6rem 1rem; margin: 2.5rem 0 3rem;
    }

    /* stickers flotando */
    .flota { position: fixed; bottom: -80px; opacity: 0.9; animation: subir linear infinite; z-index: 0; pointer-events: none; }
    .flota img { width: 72px; height: auto; }
    .flota.emoji { font-size: 1.7rem; }
    @keyframes subir {
        0%   { transform: translateY(0) rotate(-8deg); opacity: 0; }
        10%  { opacity: 0.9; }
        50%  { transform: translateY(-55vh) rotate(8deg); }
        100% { transform: translateY(-115vh) rotate(-8deg); opacity: 0; }
    }

    /* fotos fantasma a los costados */
    .fantasma {
        position: fixed; width: min(22vw, 120px); border: 5px solid #fff; border-radius: 14px;
        box-shadow: 0 6px 16px rgba(154, 140, 255, 0.4); opacity: 0; pointer-events: none; z-index: 1;
        animation: fantasma ease-in-out infinite;
    }
    @keyframes fantasma {
        0%   { opacity: 0;   transform: translateY(14px) scale(0.92) rotate(var(--rot)); }
        25%  { opacity: 0.6; transform: translateY(0) scale(1) rotate(var(--rot)); }
        65%  { opacity: 0.6; transform: translateY(-10px) scale(1) rotate(var(--rot)); }
        100% { opacity: 0;   transform: translateY(-24px) scale(0.95) rotate(var(--rot)); }
    }

    /* globos con frases */
    .globo {
        position: fixed; bottom: -170px; width: 96px; height: 116px; border-radius: 50% 50% 48% 48%;
        display: flex; align-items: center; justify-content: center; text-align: center;
        padding: 10px; color: #fff; font-weight: 700; font-size: 0.85rem; line-height: 1.15;
        box-shadow: inset -8px -8px 0 rgba(0, 0, 0, 0.08); z-index: 50; pointer-events: none;
        animation: globo linear forwards; text-shadow: 0 1px 2px rgba(0, 0, 0, 0.2);
    }
    .globo::after {
        content: ""; position: absolute; bottom: -28px; left: 50%; width: 2px; height: 28px; background: rgba(255,255,255,0.8);
    }
    @keyframes globo {
        0%   { transform: translate(0, 0); }
        25%  { transform: translate(16px, -35vh); }
        50%  { transform: translate(-14px, -70vh); }
        75%  { transform: translate(14px, -105vh); }
        100% { transform: translate(0, -150vh); }
    }

    .stButton > button {
        background: linear-gradient(90deg, #ff8fbd, #9a8cff); color: white; border: none;
        border-radius: 999px; font-weight: 700; padding: 0.5rem 1.4rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

MIMES = {".png": "image/png", ".webp": "image/webp", ".gif": "image/gif",
         ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml"}
EXT_FOTOS = {".jpg", ".jpeg", ".png", ".webp"}
EXT_VIDEOS = {".mp4", ".webm", ".mov"}


@st.cache_data(show_spinner=False)
def miniatura(ruta: str, ancho: int = 700) -> str:
    """Achica la foto y la devuelve en base64 para que cargue rápido en el celular."""
    img = ImageOps.exif_transpose(Image.open(ruta)).convert("RGB")
    img.thumbnail((ancho, ancho * 2))
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=80, optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


EXT_JPG = {".jpg", ".jpeg", ".jfif"}


def quitar_fondo_blanco(ruta: Path) -> str:
    """Los jpg/jfif no tienen transparencia: borra el fondo claro que toca los bordes."""
    img = Image.open(ruta).convert("RGBA")
    img.thumbnail((220, 220))
    w, h = img.size
    for punto in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
        ImageDraw.floodfill(img, punto, (255, 255, 255, 0), thresh=45)
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


@st.cache_data(show_spinner=False)
def cargar_stickers(carpetas: tuple) -> list:
    salida = []
    for c in carpetas:
        carpeta = Path(c)
        if not carpeta.exists():
            continue
        for p in sorted(carpeta.glob("*")):
            ext = p.suffix.lower()
            try:
                if ext in EXT_JPG or ext == ".jfif":
                    salida.append(quitar_fondo_blanco(p))
                elif ext in MIMES:
                    salida.append(f"data:{MIMES[ext]};base64,{base64.b64encode(p.read_bytes()).decode()}")
            except Exception:
                continue
    return salida


def html_flotantes(stickers):
    emojis = ["🎀", "💖", "⭐", "🌈", "🍓", "☁️", "🐰", "🐶"]
    h = ""
    for _ in range(14):
        estilo = (f"left:{random.randint(2, 92)}%; animation-duration:{random.randint(10, 20)}s; "
                  f"animation-delay:{random.randint(0, 12)}s;")
        if stickers:
            h += f"<div class='flota' style='{estilo}'><img src='{random.choice(stickers)}'></div>"
        else:
            h += f"<div class='flota emoji' style='{estilo}'>{random.choice(emojis)}</div>"
    return h


def html_fantasmas(fotos):
    """Fotos que aparecen y desaparecen en los costados."""
    if not fotos:
        return ""
    h = ""
    elegidas = random.sample(fotos, min(8, len(fotos)))
    for i, foto in enumerate(elegidas):
        lado = "left:-8px;" if i % 2 == 0 else "right:-8px;"
        rot = random.choice([-8, -5, 5, 8])
        estilo = (f"{lado} top:{random.randint(8, 78)}vh; --rot:{rot}deg; "
                  f"animation-duration:{random.randint(9, 15)}s; animation-delay:{random.randint(0, 14)}s;")
        h += f"<img class='fantasma' style='{estilo}' src='data:image/jpeg;base64,{miniatura(str(foto), 240)}'>"
    return h


def html_globos():
    colores = ["#ff8fbd", "#b388ff", "#6cc4ff", "#ffc94d", "#7dd9b0", "#ff9a9a"]
    h = ""
    for _ in range(12):
        estilo = (f"left:{random.randint(2, 84)}%; background:{random.choice(colores)}; "
                  f"animation-duration:{random.uniform(8, 13):.1f}s; animation-delay:{random.uniform(0, 3):.1f}s;")
        h += f"<div class='globo' style='{estilo}'><span>{random.choice(FRASES_GLOBOS)}</span></div>"
    return h


def html_collage(items, inicio):
    rots = [-3, 2, -1.5, 3, -2.5, 1.5]
    h = "<div class='collage'>"
    for k, (foto, frase) in enumerate(items):
        rot = rots[(inicio + k) % len(rots)]
        h += (f"<figure class='polaroid' style='--rot:{rot}deg'>"
              f"<img src='data:image/jpeg;base64,{miniatura(str(foto))}'>"
              f"<figcaption>{frase}</figcaption></figure>")
    return h + "</div>"


# ---------- Archivos ----------
archivos = (
    sorted(p for p in CARPETA_FOTOS.glob("*") if p.suffix.lower() in EXT_FOTOS | EXT_VIDEOS)
    if CARPETA_FOTOS.exists() else []
)
solo_fotos = [p for p in archivos if p.suffix.lower() in EXT_FOTOS]

# ---------- Fondo animado ----------
st.markdown(html_flotantes(cargar_stickers(tuple(str(c) for c in CARPETAS_STICKERS))), unsafe_allow_html=True)
st.markdown(html_fantasmas(solo_fotos), unsafe_allow_html=True)
globos_ph = st.empty()

# ---------- Encabezado ----------
if HEADER.exists():
    st.image(str(HEADER), use_container_width=True)

st.markdown(
    f"""<div class="titulo">Feliz cumpleaños,<br>{NOMBRE}</div>
<div class="deco">🎀 🌈 🎀</div>
<div class="sub">Hice esto para ti</div>""",
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns([1, 2, 1])
with c2:
    toco_boton = st.button("Más globos 🎈", use_container_width=True)

if "globos" not in st.session_state:
    st.session_state.globos = True
    toco_boton = True
if toco_boton:
    globos_ph.markdown(html_globos(), unsafe_allow_html=True)

st.write("")

# ---------- Collage de fotos y videos ----------
if not archivos:
    st.warning(f"Crea una carpeta llamada '{CARPETA_FOTOS}' junto a este archivo y mete tus fotos ahí.")
else:
    rnd = random.Random(42)
    frases = []
    while len(frases) < len(archivos):
        lote = FRASES[:]
        rnd.shuffle(lote)
        frases.extend(lote)

    bloque, contador = [], 0
    for i, archivo in enumerate(archivos):
        if archivo.suffix.lower() in EXT_VIDEOS:
            if bloque:
                st.markdown(html_collage(bloque, contador), unsafe_allow_html=True)
                contador += len(bloque)
                bloque = []
            st.video(str(archivo))
            st.markdown(f"<div class='frase'>{frases[i]}</div>", unsafe_allow_html=True)
        else:
            bloque.append((archivo, frases[i]))
    if bloque:
        st.markdown(html_collage(bloque, contador), unsafe_allow_html=True)

st.markdown(f"<div class='final'>{MENSAJE_FINAL} 🎀</div>", unsafe_allow_html=True)
