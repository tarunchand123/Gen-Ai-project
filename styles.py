"""3D styling and HTML helpers for the Streamlit UI."""
import random

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@400;600;800&display=swap');

html, body, [class*="css"], .stApp { font-family: 'Sora', sans-serif; }
.stApp {
    background:
        radial-gradient(1100px 600px at 10% -10%, #0f4a4a 0%, transparent 60%),
        radial-gradient(900px 500px at 100% 0%, #3b1f4f 0%, transparent 55%),
        #05161a;
    color: #e3f6f1;
}
header[data-testid="stHeader"] { background: transparent; }
.block-container { position: relative; z-index: 1; padding-top: 2rem; max-width: 1100px; }
[data-testid="stSidebar"] {
    background: rgba(6, 26, 30, 0.8); backdrop-filter: blur(14px);
    border-right: 1px solid rgba(120, 230, 200, 0.2);
}

/* spinning coins */
.scene { position: fixed; inset: 0; perspective: 900px; pointer-events: none;
         z-index: -1; overflow: hidden; }
.coin { position: absolute; width: var(--s); height: var(--s); transform-style: preserve-3d;
        opacity: 0.6;
        animation: flip var(--d) linear infinite,
                   bob calc(var(--d) * 2) ease-in-out infinite alternate;
        animation-delay: var(--dl); }
.coin span { position: absolute; inset: 0; border-radius: 50%; display: grid; place-items: center;
             font-weight: 800; font-size: calc(var(--s) * 0.5); color: #6b4300;
             background: radial-gradient(circle at 30% 28%, #fff0b3, #f0b73a 55%, #a46b05);
             border: 3px solid #ffe9a0;
             box-shadow: inset 0 0 0 4px rgba(120, 70, 0, 0.35), 0 0 24px rgba(255, 190, 60, 0.25);
             backface-visibility: hidden; }
.coin .b { transform: rotateY(180deg); }
@keyframes flip { from { transform: rotateX(18deg) rotateY(0); }
                  to   { transform: rotateX(18deg) rotateY(360deg); } }
@keyframes bob  { from { translate: 0 0; } to { translate: 0 -70px; } }

/* extruded gold title */
.hero { perspective: 1000px; text-align: center; padding: 0.5rem 0 1.5rem; }
.hero .title {
    display: inline-block; font-size: 3.1rem; font-weight: 800; color: #ffd978;
    text-shadow: 1px 1px 0 #d9a21f, 2px 2px 0 #c28f17, 3px 3px 0 #ab7c10,
                 4px 4px 0 #946a0b, 5px 5px 0 #7d5807, 8px 10px 18px rgba(0, 0, 0, 0.7);
    animation: sway 8s ease-in-out infinite alternate;
}
.hero .sub { color: #8fd8c4; margin-top: 0.4rem; }
@keyframes sway { from { transform: rotateX(14deg) rotateY(-14deg); }
                  to   { transform: rotateX(14deg) rotateY(14deg); } }

/* tilted cards */
.tiles { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; margin: 16px 0; }
.tile, .card3d, .result {
    background: linear-gradient(145deg, rgba(20, 88, 86, 0.6), rgba(6, 28, 34, 0.75));
    border: 1px solid rgba(120, 230, 200, 0.3); border-radius: 18px;
    transform: perspective(800px) rotateY(-8deg) rotateX(4deg);
    transition: transform 0.35s ease, box-shadow 0.35s ease;
    box-shadow: 12px 14px 28px rgba(0, 0, 0, 0.45), inset 0 0 18px rgba(120, 230, 200, 0.1);
}
.tile { padding: 14px 16px; }
.tile .v { font-size: 1.4rem; font-weight: 800; color: #ffffff; }
.tile .l { font-size: 0.85rem; color: #8fd8c4; }
.card3d { padding: 22px 26px; margin-top: 1rem; }
.result { padding: 28px 34px; margin-top: 1.4rem; text-align: center;
          transform: perspective(1000px) rotateX(6deg); }
.result .eq { font-size: 1.15rem; color: #8fd8c4; }
.result .big { font-size: 3.3rem; font-weight: 800; color: #ffd978;
               text-shadow: 1px 1px 0 #c28f17, 2px 2px 0 #ab7c10, 3px 3px 0 #946a0b,
                            6px 8px 14px rgba(0, 0, 0, 0.6); word-break: break-word; }
.result .rate { margin-top: 6px; color: #cfeee6; }
.tile:hover, .card3d:hover {
    transform: perspective(800px) rotateY(0) rotateX(0) translateZ(30px) scale(1.04);
    box-shadow: 0 22px 40px rgba(0, 0, 0, 0.55), 0 0 26px rgba(90, 230, 190, 0.3);
}
.result:hover {
    transform: perspective(1000px) rotateX(0) translateZ(24px) scale(1.02);
    box-shadow: 0 24px 44px rgba(0, 0, 0, 0.55), 0 0 30px rgba(255, 200, 80, 0.25);
}

/* chunky 3D buttons */
.stButton > button {
    background: linear-gradient(180deg, #ffd978, #f0b73a); color: #3b2500; font-weight: 700;
    border: none; border-bottom: 5px solid #a46b05; border-radius: 12px;
    box-shadow: 0 8px 16px rgba(0, 0, 0, 0.4);
    transition: transform 0.12s ease, border-bottom-width 0.12s ease;
}
.stButton > button:hover { transform: translateY(-2px); color: #3b2500; }
.stButton > button:active { transform: translateY(4px); border-bottom-width: 1px; }

@media (prefers-reduced-motion: reduce) { .coin, .hero .title { animation: none; } }
@media (max-width: 800px) {
    .tiles { grid-template-columns: 1fr; }
    .hero .title { font-size: 2.1rem; }
    .result .big { font-size: 2.2rem; }
}
</style>
"""


def coins_html(n: int = 10) -> str:
    rnd = random.Random(11)
    glyphs = ["$", "€", "£", "¥", "₹", "₩", "฿", "₣"]
    coins = []
    for i in range(n):
        g = glyphs[i % len(glyphs)]
        coins.append(
            f"<div class='coin' style='--s:{rnd.randint(46, 96)}px;--d:{rnd.randint(7, 14)}s;"
            f"--dl:-{rnd.randint(0, 10)}s;left:{rnd.randint(2, 94)}%;top:{rnd.randint(6, 88)}%'>"
            f"<span class='a'>{g}</span><span class='b'>{g}</span></div>"
        )
    return f"<div class='scene'>{''.join(coins)}</div>"


def tile(label: str, value: str) -> str:
    return f"<div class='tile'><div class='v'>{value}</div><div class='l'>{label}</div></div>"
