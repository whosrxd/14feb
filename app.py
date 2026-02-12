import streamlit as st
import os
import base64
import streamlit.components.v1 as components

st.set_page_config(page_title="Mi Papoi <3")

st.markdown(
    "<h1 style='text-align:center; color:white; font-size:64px;'>¿Sabías que...?</h1>",
    unsafe_allow_html=True
)

st.markdown("""
<style>
.block-container { padding: 0rem; }

.stApp {
    background: linear-gradient(135deg, #f48fb1, #f8bbd0);
}

header {visibility: hidden;}
footer {visibility: hidden;}
.main { padding: 0; }
</style>
""", unsafe_allow_html=True)


# ---------- funciones base64 ----------
def to_base64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


# ---------- imágenes ----------
carpeta = "assets"
imagenes = sorted([
    os.path.join(carpeta, f)
    for f in os.listdir(carpeta)
    if f.lower().endswith((".jpg", ".jpeg", ".png"))
])

textos = [
    "¿Sabías que lo primero que noté de ti fueron tus labios?",
    "¿Sabías que la primera vez que armé algo así fue contigo?",
    "¿Sabías que tu sonrisa es la única que me vuelve loco?",
    "¿Sabías que jamás me había sacado tantas fotos con alguien como contigo?",
    "¿Sabías que incluso en los peores momentos me quedaré a tu lado?",
    "¿Sabías que me encanta sostener tu mano porque queda tu olor en la mía?",
    "¿Sabías que amo que tomes fotos sin que me dé cuenta?",
    "¿Sabías que me haces demasiado feliz?",
    "¿Sabías que la comida sabe más rica a tu lado?",
    "¿Sabías que estoy emocionado por más momentos contigo?",
    "¿Sabías que eres mi lugar seguro?",
    "¿Sabías que estoy muuuy enamorado de ti?",
    "¿Sabías que te amo con toda mi alma?",
    "¿Sabías que quiero pasar el resto de mi vida contigo?",
    "¿Quieres ser mi San Valentín?",
]

imagenes_base64 = [to_base64(img) for img in imagenes]

# ---------- AUDIO BASE64 ----------
audio_base64 = to_base64("assets/music/cancion.mp3")


# ---------- slides ----------
slides_html = ""
for img, txt in zip(imagenes_base64, textos):
    slides_html += f"""
    <div class="slide">
        <img src="data:image/jpg;base64,{img}">
        <div class="caption">{txt}</div>
    </div>
    """


# ---------- HTML ----------
html = f"""
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>
body {{
    margin: 0;
    background: transparent;
    font-family: sans-serif;
}}

.slider {{
    position: relative;
    width: 80vw;
    max-width: 900px;
    height: 60vh;
    margin: 30px auto;
}}

.slide {{
    display: none;
    width: 100%;
    height: 100%;
}}

.slide img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    border-radius: 28px;
}}

.caption {{
    position: absolute;
    bottom: 35px;
    width: 100%;
    text-align: center;
    color: white;
    font-size: 20px;
    font-weight: 600;
    text-shadow: 0 0 14px rgba(0,0,0,1);
}}

.prev, .next {{
    cursor: pointer;
    position: absolute;
    top: 50%;
    transform: translateY(-50%);
    padding: 16px 20px;
    color: white;
    font-size: 36px;
    background: rgba(0,0,0,0.35);
    border-radius: 50%;
}}

.prev {{ left: 18px; }}
.next {{ right: 18px; }}

.final-buttons {{
    position: absolute;
    bottom: 90px;
    width: 100%;
    text-align: center;
    display: none;
}}

.btn {{
    font-size: 22px;
    padding: 14px 28px;
    margin: 10px;
    border: none;
    border-radius: 30px;
    cursor: pointer;
}}

.btn-si {{
    background: #ff4fa3;
    color: white;
}}

.btn-no {{
    background: #eee;
    color: #333;
    position: relative;
}}

.final-screen {{
    display: none;
    text-align: center;
    color: white;
    margin-top: 120px;
}}

.hearts {{
    font-size: 40px;
    animation: float 1s infinite alternate;
}}

@keyframes float {{
    from {{ transform: translateY(0); }}
    to {{ transform: translateY(-12px); }}
}}
</style>
</head>

<body>

<!-- AUDIO -->
<audio id="musica" loop>
  <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mpeg">
</audio>

<!-- SLIDER -->
<div id="slider" class="slider">
{slides_html}

<a class="prev" onclick="plusSlides(-1)">❮</a>
<a class="next" onclick="plusSlides(1)">❯</a>

<div class="final-buttons" id="finalButtons">
    <button class="btn btn-si" onclick="goToInvitation()">SI 💗</button>
    <button class="btn btn-no" id="btnNo">NO :(</button>
</div>
</div>

<!-- FINAL -->
<div class="final-screen" id="finalScreen">
    <p style="font-size:22px;">Aún hay mucho que nos falta por hacer mi amor, y como te dije, no estoy seguro de a donde lleguemos pero quiero intentarlo, intentarlo y dar todo de mi porque me haces sentir seguro, especial, me haces sentir yo <3 </p>
    <br>
    <br>
    <br>
    <h1>💌 NOS VEMOS EL 14 💌</h1>
    <p style="font-size:22px;">
        Oriental Wok, 4:00 p.m.<br>
        Prometo darte el mejor 14 de febrero de tu vida ❤️
    </p>
    <div class="hearts">💖 💕 💗 💓 💞</div> 
    <br>
    <br>
    <br>
    <p style="font-size:22px;"> ¿Sabías que siempre vas a tener mi corazón? </p>
</div>

<script>
let slideIndex = 1;
showSlides(slideIndex);

function plusSlides(n) {{
  showSlides(slideIndex += n);
}}

function showSlides(n) {{
  let slides = document.getElementsByClassName("slide");
  let finalButtons = document.getElementById("finalButtons");

  if (n > slides.length) slideIndex = slides.length;
  if (n < 1) slideIndex = 1;

  for (let s of slides) s.style.display = "none";

  slides[slideIndex-1].style.display = "block";

  finalButtons.style.display = (slideIndex === slides.length) ? "block" : "none";
}}

const btnNo = document.getElementById("btnNo");

btnNo.addEventListener("mouseover", () => {{
    const x = Math.random() * 250 - 125;
    const y = Math.random() * 200 - 100;
    btnNo.style.transform = `translate(${{x}}px, ${{y}}px)`;
}});

function goToInvitation() {{
    document.getElementById("slider").style.display = "none";
    document.getElementById("finalScreen").style.display = "block";

    // ocultar título
    const title = window.parent.document.querySelector("h1");
    if (title) title.style.display = "none";

    // reproducir música
    const audio = document.getElementById("musica");
    if (audio) audio.play();
}}
</script>

</body>
</html>
"""

components.html(html, height=650)