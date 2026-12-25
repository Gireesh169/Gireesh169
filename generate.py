"""Draws assets/hero.svg: an original swordsman slashing across your contribution heatmap."""
import json, os, random, urllib.request

USER = os.getenv("GH_USER", "Gireesh169")
W, H, CYCLE, X0, X1 = 900, 290, 10.0, -60, 960
COLORS = ["#232a47", "#4a3b78", "#7a4f9e", "#c96f7b", "#ffb45c"]
LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]

def contributions():
    token = os.getenv("GITHUB_TOKEN")
    if not token:  # preview only: made-up pattern
        random.seed(7)
        return [[random.choices(range(5), [40, 25, 18, 11, 6])[0] for _ in range(7)] for _ in range(53)], None
    q = """query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{
      totalContributions weeks{contributionDays{contributionLevel}}}}}}"""
    req = urllib.request.Request("https://api.github.com/graphql",
        json.dumps({"query": q, "variables": {"u": USER}}).encode(),
        {"Authorization": f"bearer {token}"})
    cal = json.load(urllib.request.urlopen(req))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    weeks = [[LEVELS.index(d["contributionLevel"]) for d in w["contributionDays"]] for w in cal["weeks"]]
    return weeks, cal["totalContributions"]

def at(x):  # second at which the swordsman reaches x
    return (x - X0) / (X1 - X0) * CYCLE

weeks, total = contributions()
cells = []
for i, week in enumerate(weeks):
    x = 105 + i * 13
    for j, lv in enumerate(week):
        cls = f' class="hit" style="animation-delay:{at(x) + j * .025:.2f}s"' if lv else ""
        cells.append(f'<rect{cls} x="{x}" y="{118 + j * 13}" width="10" height="10" rx="2" fill="{COLORS[lv]}"/>')

stars = "".join(f'<circle cx="{(i*137)%W}" cy="{(i*61)%100+6}" r="{1+(i%3==0)*.6}" fill="#fff" opacity=".35"/>' for i in range(34))
embers = "".join(f'<circle class="ember" style="animation-delay:-{i*.43:.2f}s" cx="{40+(i*83)%830}" cy="270" r="2" fill="#ffb45c"/>' for i in range(14))
label = f"{total} contributions in the last year" if total is not None else "Preview with sample data"

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" role="img" aria-label="A swordsman slashing across a contribution heatmap">
<style>
text{{font-family:Georgia,'Times New Roman',serif;fill:#f6efe4}}
.hit{{transform-box:fill-box;transform-origin:center;animation:hit {CYCLE}s infinite}}
@keyframes hit{{0%{{transform:scale(1.7) rotate(45deg);fill:#fff}}5%{{transform:scale(.45) rotate(90deg);fill:#ffd9a0}}14%,100%{{transform:none}}}}
.run{{animation:run {CYCLE}s linear infinite}}
@keyframes run{{from{{transform:translateX({X0}px)}}to{{transform:translateX({X1}px)}}}}
.bob{{animation:bob .32s ease-in-out infinite alternate}}
@keyframes bob{{to{{transform:translateY(-4px)}}}}
.leg{{animation:leg .32s ease-in-out infinite alternate}}
.leg2{{animation-delay:-.32s}}
@keyframes leg{{from{{transform:rotate(34deg)}}to{{transform:rotate(-34deg)}}}}
.scarf{{animation:flap .5s ease-in-out infinite alternate}}
@keyframes flap{{to{{transform:skewY(9deg)}}}}
.blade{{animation:swing .65s cubic-bezier(.7,0,.2,1) infinite}}
@keyframes swing{{0%,30%{{transform:rotate(-95deg)}}55%,75%{{transform:rotate(55deg)}}100%{{transform:rotate(-95deg)}}}}
.arc{{animation:arc .65s infinite;opacity:0}}
@keyframes arc{{0%,32%{{opacity:0}}48%{{opacity:1}}80%,100%{{opacity:0}}}}
.ember{{animation:rise 6s linear infinite}}
@keyframes rise{{from{{transform:translateY(0);opacity:.9}}to{{transform:translateY(-210px);opacity:0}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.run{{transform:translateX(40px)}}}}
</style>
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#0f1330"/><stop offset="1" stop-color="#2b1e47"/></linearGradient></defs>
<rect width="{W}" height="{H}" rx="14" fill="url(#sky)"/>{stars}
<circle cx="805" cy="55" r="30" fill="#f6e3b4"/><circle cx="793" cy="47" r="28" fill="#141735"/>
<text x="40" y="52" font-size="30">Gireesh Davaleswarapu</text>
<text x="40" y="80" font-size="15" opacity=".8">Java and Spring Boot backends, databases, AWS and deep learning</text>
{"".join(cells)}
<text x="105" y="232" font-size="13" opacity=".7">{label}</text>
{embers}
<g class="run"><g transform="translate(0 165)"><g class="bob">
 <path class="scarf" d="M-4-14 Q-28-22-52-10 Q-30-12-6-6Z" fill="#f0a23a"/>
 <g transform="translate(-4 20)"><path class="leg" d="M-3 0h7l1 26h9v5h-15Z" fill="#11142b" stroke="#8f9be0"/></g>
 <g transform="translate(5 20)"><path class="leg leg2" d="M-3 0h7l1 26h9v5h-15Z" fill="#11142b" stroke="#8f9be0"/></g>
 <path d="M-7-16 L10-16 L17 24 L-20 28 Z" fill="#3b4a9a" stroke="#aab4ee" stroke-width="1.5"/>
 <path d="M-13 9h27" stroke="#f0a23a" stroke-width="4"/>
 <circle cx="2" cy="-23" r="9" fill="#e8b48c"/>
 <path d="M-21-24 L2-43 L27-24 Q3-31-21-24Z" fill="#d9b978" stroke="#8a6a35" stroke-width="1.5"/>
 <circle cx="6" cy="-22" r="1.6" fill="#11142b"/>
 <path class="arc" d="M22-46 Q84-6 26 42 Q60-4 22-46Z" fill="#ffd38a"/>
 <g transform="translate(9-4)"><g class="blade"><path d="M0 0h13" stroke="#e8b48c" stroke-width="5" stroke-linecap="round"/><path d="M14-6v12" stroke="#f0a23a" stroke-width="3"/><path d="M15-2 Q40-5 58-9 Q42 2 15 2Z" fill="#eef4ff"/></g></g>
</g></g></g>
</svg>'''
os.makedirs("assets", exist_ok=True)
open("assets/hero.svg", "w").write(svg)
