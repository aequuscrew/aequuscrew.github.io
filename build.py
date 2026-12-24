# Builds the AEQUUS Devices site: index.html + one page per device. Run: python3 build.py
# Edit LINKS / VIDEOS below and rebuild when checkout links or videos change.
import html

LINKS = {  # checkout links; "" = button shows "Available soon"
    "quantize-live": "https://buy.polar.sh/polar_cl_kqDGpK17T1kkm0GEOz8GP0sze64Ju0rxg20Wi2ai7oT",
    "quantize": "https://buy.polar.sh/polar_cl_kqDGpK17T1kkm0GEOz8GP0sze64Ju0rxg20Wi2ai7oT",
    "chords": "",
    "bass": "",
    "flow": "",
}
M4L = {  # maxforlive.com pages
    "quantize-live": "https://maxforlive.com/library/device/18086/aequus-quantize-live",
}
VIDEOS = {  # YouTube video ids, e.g. "dQw4w9WgXcQ"; "" = no video section
    "quantize-live": "", "quantize": "", "chords": "", "bass": "", "flow": "",
}
SITE = "https://aequuscrew.github.io"
MAIL = "aequuscollective@gmail.com"
e = html.escape

PRODUCTS = [
 dict(slug="quantize-live", name="Quantize Live", word="QUANTIZE <em>LIVE</em>", kind="MIDI Effect", price="free",
      card="quantize-live.jpg", cover="quantize-live-cover.jpg",
      tagline="Real-time quantize that keeps the groove human.",
      desc="Tightens your timing while you play. Early notes wait for the grid, late notes play right away, and notes that are far from the grid stay exactly as you played them.",
      short="Tighten your timing while you play, with no extra latency.",
      facts=[("TYPE", "MIDI effect"), ("PRICE", "Free"), ("LIVE", "12.2 or newer"), ("LANGUAGES", "English, Russian")],
      features=[
        ("ql-ui.jpg", "The whole device at a glance", "Quantize Live in Ableton Live",
         "One strip, everything in view: mode on the left, the beat radar in the middle, the knobs on the right.",
         ["AMOUNT: how hard notes are pulled to the grid",
          "WINDOW: how early a note may be and still wait for the grid",
          "CATCH: only notes close to the grid get moved, the rest stay human",
          "SWING and GRID for the feel and the grid size"]),
        ("quantize-live-cover.jpg", "Five modes, five feels", "Modes: Drums, Pads, Chords, Bass, Melody",
         "Drag the logo or click it to switch between Drums, Pads, Chords, Bass and Melody. Each mode loads settings made for that part, so drums snap tight while pads breathe.",
         ["Drums: tight, for beats and percussion", "Pads and Chords: notes played together land together",
          "Bass and Melody: gentle, keeps phrasing"]),
        ("ql-ui.jpg", "No added latency", "The beat radar: blue is how you played, orange is where it sounded",
         "Most real-time quantizers delay every note. Quantize Live only holds notes that come early and lets late notes through at once, so the instrument still feels immediate under your fingers.",
         ["The round radar shows each note: blue where you played it, orange where it landed",
          "QUANTIZE ON / BYPASS to compare in a click"]),
      ],
      steps=[("Put it before your instrument", "Drop Quantize Live on a MIDI track, before the synth or drum rack."),
             ("Pick a mode", "Drag the logo to Drums, Pads, Chords, Bass or Melody."),
             ("Play", "Turn AMOUNT and CATCH until it feels tight but still yours."),
             ("Record the result", "To record the quantized notes, record on a second MIDI track with MIDI From set to this track and Post FX.")],
      faq=[("Does it add latency?", "No. Early notes wait for the grid, late notes play immediately. Nothing is delayed beyond the grid."),
           ("Why does my recorded clip have the original timing?", "Live records MIDI before MIDI effects. Record on a second track with MIDI From set to the Quantize Live track and Post FX, or clean the clip with AEQUUS Quantize."),
           ("Does it work on Mac?", "It is built for Live 12 on both systems. It was made and tested on Windows; macOS has been tested less, so tell us if anything looks wrong.")],
      related=["quantize", "chords"]),
 dict(slug="quantize", name="Quantize", word="QUANTIZE", kind="MIDI Tool", price="free",
      card="quantize.jpg", cover="quantize-tool-cover.jpg",
      tagline="Clean up recorded clips without losing the feel.",
      desc="A MIDI Tool for the clip's Transform panel. Move notes only as far as they need, keep chords together and choose what happens to note lengths, with a before and after view right in the clip.",
      short="Clean up recorded clips and keep the groove human.",
      facts=[("TYPE", "MIDI Tool (Transform)"), ("PRICE", "Free"), ("LIVE", "12.2 or newer"), ("LANGUAGES", "English, Russian")],
      features=[
        ("qt-ui.jpg", "Lives inside the clip", "AEQUUS Quantize in the Transform panel",
         "Open a MIDI clip, pick AEQUUS Quantize in the Transform panel and turn the knobs. With Auto on, the notes move as you turn.",
         ["STRENGTH: how far notes move toward the grid", "CATCH: which notes get moved at all",
          "SWING: late in-between notes for a swung feel", "CHORD: notes played together land together"]),
        ("quantize-tool-cover.jpg", "Note lengths your way", "Length modes and before/after view",
         "Choose what happens to note lengths: Keep, Snap ends, Legato or Mono. Blue outlines show how you played, orange shows where the notes land.",
         ["Five modes, like Quantize Live: Drums, Pads, Chords, Bass, Melody",
          "Hover any control for a short explanation"]),
      ],
      steps=[("Copy it to MIDI Tools", "Put the file into User Library / MIDI Tools / Max Transformations."),
             ("Open a clip", "Open any MIDI clip and the Transform panel."),
             ("Select notes", "Select the notes to fix, or all of them."),
             ("Turn the knobs", "With Auto on the result updates live; otherwise press Transform.")],
      faq=[("I can't see it in the Transform panel.", "It must be in User Library / MIDI Tools / Max Transformations, not in Presets. Restart Live after copying."),
           ("Does it work in Live 11?", "No. MIDI Tools exist only in Live 12."),
           ("Can I undo it?", "Yes, it is a normal clip edit: Ctrl+Z / Cmd+Z.")],
      related=["quantize-live", "chords"]),
 dict(slug="chords", name="Chords", word="CHORDS", kind="MIDI Effect", price="pwyw",
      card="chords.jpg", cover="chords-cover.jpg",
      tagline="One key, a whole chord in your scale.",
      desc="Play one key at a time and AEQUUS Chords builds a full chord that fits your song's scale, picked by mood, then shows you where to go next right on the keyboard.",
      short="One key plays a whole chord in your scale, picked by mood.",
      facts=[("TYPE", "MIDI effect"), ("PRICE", "Pay what you want, from $3"), ("LIVE", "12.2 or newer"), ("LANGUAGES", "English, Russian")],
      features=[
        ("chords-ui.jpg", "Moods instead of genres", "Chords with next-chord hints on the keyboard",
         "Choose a mood: Dark, Melancholic, Dreamy, Euphoric, Club or Hypnotic. The mood shapes the chord colours, the voicing and the suggestions.",
         ["Chord degrees 3 5 7 9 11 13, types Chord, Sus2, Sus4, 4ths, Shell, Power",
          "Voicings Stack, Tight, Drop 2, Open, plus OCT",
          "LOCK keeps everything inside the scale"]),
        ("chords-ui.jpg", "Always know what to play next", "Blue numbers show good next chords",
         "Blue numbers on the keyboard show good next chords, and NEXT lists them by name. Click one to hear it first.",
         ["FRESH: how unusual the suggestions are", "VARY: how often they change",
          "FLOW: smooth voice leading from chord to chord"]),
        ("chords-notes.jpg", "Notes mode for melodies", "NOTES mode: one note at a time over the chord track",
         "Switch to NOTES and play a melody one note at a time, with hints that fit the chord another AEQUUS Chords is playing.",
         ["HOLD keeps a chord ringing for pads", "TIE does not retrigger shared notes", "STRUM and BASS for extra movement"]),
        ("chords-ui.jpg", "PRINT what you played", "PRINT and THRU in the bottom bar",
         "Play your chords while the song runs, stop and press PRINT. The full chords land in a MIDI clip on the same track, in the same bars, exactly as you played them, strum and all. No second track, no routing.", ["THRU turns on by itself so the clip plays as written", "AEQUUS Bass keeps following the printed chords"]),
        ("bass-gen.jpg", "Works with AEQUUS Bass", "AEQUUS Bass follows the chords automatically",
         "Every chord you play is sent to AEQUUS Bass on any other track, with no routing. The bass follows your harmony by itself.", []),
      ],
      steps=[("Set your scale", "Choose the song's scale in Live with the Scale button."),
             ("Put Chords before a synth", "Drop AEQUUS Chords on a MIDI track with a pad or keys sound."),
             ("Pick a mood", "Drag the logo to the feeling you want."),
             ("Play and PRINT", "Follow the blue numbers to the next chord, then press PRINT to turn it into a clip.")],
      faq=[("The chords are not in my key.", "Set the Scale in Live and keep LOCK on."),
           ("How do I record the full chords?", "Live records the keys you press, before MIDI effects. Record on a second MIDI track with MIDI From set to the Chords track and Post FX."),
           ("Why pay what you want?", "Pay what feels fair to you, from a small minimum. It keeps new AEQUUS devices coming.")],
      related=["bass", "quantize-live"]),
 dict(slug="bass", name="Bass", word="BASS", kind="MIDI Effect", price="pwyw",
      card="bass.jpg", cover="bass-cover.jpg",
      tagline="A bassline that follows your chords.",
      desc="AEQUUS Bass listens to the chords from AEQUUS Chords on any other track, or to your song's scale, and always lands on the right notes. Play it, let it groove by itself, roll a new 4-bar phrase, then print it to a clip.",
      short="Play, generate and print basslines that follow your chords.",
      facts=[("TYPE", "MIDI effect"), ("PRICE", "Pay what you want, from $3"), ("LIVE", "12.2 or newer"), ("LANGUAGES", "English, Russian")],
      features=[
        ("bass-play.jpg", "PLAY: you play the rhythm", "PLAY mode: white keys are roles of the current chord",
         "The white keys C to B play roles of the current chord: root, octave, fifth, third, seventh, low root and approach. You play the rhythm, the device picks the right notes, even when the chord changes.", []),
        ("bass-auto.jpg", "AUTO: the bass plays by itself", "AUTO mode with the Offbeat style",
         "Press play in Live and the bass grooves on its own. Drag the logo to pick a style: Offbeat, Rolling, Pump, Synco, Sub, Walk or GEN.",
         ["GATE, FILL, ACCENT, SWING and SLIDE for the feel", "THRU by default, so it never touches an existing bassline"]),
        ("bass-gen.jpg", "GEN: a new phrase with every roll", "GEN writes a 4-bar phrase over your chords",
         "GEN writes a 4-bar phrase over your chords in forms like AAAB, AABA, ABAB or AABC. The line is built from short motifs that move with the chord, so it sounds like a phrase, not random notes.",
         ["ROLL: a whole new line. ROLL B: a new answer, the main line stays",
          "GROOVE: Offbeat, Rolling, Synco, Long, Octave, Walk, or let the dice pick",
          "DENSITY, CHAOS, HOLD and START to shape it"]),
        ("bass-phrase.jpg", "PRINT it to a clip", "PRINT turns the bass into a MIDI clip in the Arrangement",
         "Play your chords in the Arrangement, stop and press PRINT. A MIDI clip appears on the bass track in the same bars, and the device switches to THRU so the clip plays alone.", []),
      ],
      steps=[("Give it its own track", "Put AEQUUS Bass on a MIDI track before your bass synth."),
             ("Play chords", "Play AEQUUS Chords on another track, or set the Scale in Live."),
             ("Choose a mode", "PLAY to play roles, AUTO to let it groove, or touch GEN to roll phrases."),
             ("Print", "Play the section in the Arrangement, stop and press PRINT.")],
      faq=[("AUTO plays nothing.", "Press play in Live and make sure the device is in AUTO, not THRU."),
           ("Does it need AEQUUS Chords?", "No. Without Chords it uses the song's scale. With Chords it follows every chord change automatically."),
           ("Why pay what you want?", "Pay what feels fair to you, from a small minimum. It keeps new AEQUUS devices coming.")],
      related=["chords", "quantize-live"]),
 dict(slug="flow", name="FLOW", word="FLOW", kind="Instrument", price="dev",
      card="flow.jpg", cover="flow-post.jpg",
      tagline="A groove box that thinks in feelings.",
      desc="Build the whole groove in one window, with its own sounds, a deep sequencer and moods instead of genres, then export every part to its own track as MIDI or with its sound.",
      short="A groove box with its own sounds and export to tracks.",
      facts=[("TYPE", "Instrument"), ("STATUS", "In development"), ("LIVE", "12.3 or newer"), ("LANGUAGES", "English, Russian")],
      features=[
        ("flow-post.jpg", "Everything for a groove in one window", "AEQUUS FLOW",
         "Eleven sounds, from kick to two toms, a sequencer down to 1/32 with velocity, swing, nudge, length, chance and ratchet per part, and a dice that builds a whole pattern by mood.",
         ["HISS texture under the groove", "SOUND page with Ableton and Serum style names and full ADSR",
          "Your own samples on any part", "Follows AEQUUS Chords", "Export each part to its own track"]),
      ],
      steps=[], faq=[], related=["chords", "bass"]),
]
from content_extra import FAQ, FLOW, CHANGELOG, REVIEWS, NEWSLETTER_ACTION
for _p in PRODUCTS:
    if _p["slug"] in FAQ: _p["faq"] = FAQ[_p["slug"]]
PRODUCTS[[q["slug"] for q in PRODUCTS].index("flow")] = FLOW
BY = {p["slug"]: p for p in PRODUCTS}

def logo(cls=""):
    rows = [["AE","QU","US"],["QU","US","AE"],["US","AE","QU"]]
    out = ""
    for i, r in enumerate(rows):
        seq = " ".join(r * 2)
        out += f'<span class="lr r{i}"><span>{seq}</span></span>'
    return f'<span class="alogo {cls}" aria-hidden="true">{out}</span>'

def tag(p):
    return {"free": '<span class="tag free">FREE</span>', "pwyw": '<span class="tag pwyw">PAY WHAT YOU WANT</span>' + ('' if LINKS.get(p["slug"]) else ' <span class="tag soon">DEC 27</span>'),
            "dev": '<span class="tag dev">IN DEVELOPMENT</span>'}[p["price"]]

def buy(p, big=True):
    url = LINKS.get(p["slug"], "")
    if p["price"] == "dev":
        return '<span class="btn off">Coming later</span>'
    if not url:
        return '<span class="btn off">Available December 27 · from $3</span>' if p["price"] == "pwyw" else '<span class="btn off">Available soon</span>'
    label = "Download free" if p["price"] == "free" else "Get it, pay what you want"
    return f'<a class="btn o" href="{e(url)}">{label}</a>'

def head(title, desc, image="og.jpg"):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/{image}">
<meta property="og:type" content="website">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%2302070A'/%3E%3Crect x='3' y='3' width='26' height='26' fill='none' stroke='%23F2EFEA' stroke-width='2'/%3E%3Crect x='8' y='14' width='16' height='4' fill='%23FC734D'/%3E%3C/svg%3E">
<link rel="stylesheet" href="style.css?v=9">
</head>
<body>
"""

def header(active=""):
    def a(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    return f"""<header><div class="wrap">
 <a class="brand" href="index.html">{logo("sm")}AEQUUS DEVICES</a>
 <nav>{a("index.html#devices", "Devices", "devices")}{a("whats-new.html", "What's new", "new")}{a("index.html#about", "About", "about")}{a("#contact", "Contact", "contact")}<a class="cta-nav" href="quantize-live.html">Get Quantize free</a></nav>
</div></header>
"""

def news_block():
    if NEWSLETTER_ACTION:
        form = f'''<form class="nl" action="{e(NEWSLETTER_ACTION)}" method="post" target="_blank">
  <label for="nl-email" class="sr">Email</label>
  <input id="nl-email" type="email" name="email" required placeholder="your@email.com" autocomplete="email">
  <input type="hidden" name="embed" value="1">
  <button class="btn o" type="submit">Subscribe</button>
 </form>
 <p class="small">One email when a new device or update is out. No spam, unsubscribe in one click.</p>'''
    else:
        form = '<div class="btns"><a class="btn o" href="https://www.instagram.com/aequuscrew">Follow @aequuscrew</a></div><p class="small">Email updates are coming soon.</p>'
    return f'''<section class="sec news"><div class="wrap two">
 <div><h2>Get new devices first</h2><p class="lead">New AEQUUS devices, updates and free tools, straight to your inbox.</p>{form}</div>
 <div><h2>Made something with AEQUUS?</h2><p class="lead">Tell us what works, what doesn't, and send your tracks. The best ones land on this site.</p>
  <div class="btns"><a class="btn g" href="mailto:{MAIL}?subject=AEQUUS%20feedback">Send feedback</a></div></div>
</div></section>
'''

def reviews_block(slug=None):
    rs = [r for r in REVIEWS if not slug or r[3] in ("", slug)]
    if not rs: return ""
    cards = "".join(f'<figure class="rev"><blockquote>“{e(q)}”</blockquote><figcaption>{e(n)} · <span>{e(w)}</span></figcaption></figure>' for q, n, w, _ in rs[:6])
    return f'<section class="sec"><div class="wrap"><h2>What producers say</h2><div class="grid revs">{cards}</div></div></section>\n'

FOOT = f"""<footer id="contact"><div class="wrap">
 <div>
  <h2>Contact</h2>
  <p>Questions or problems with a device: <a href="mailto:{MAIL}">{MAIL}</a></p>
  <p>Instagram: <a href="https://www.instagram.com/aequuscrew">@aequuscrew</a></p>
 </div>
 <p class="small">© 2026 AEQUUS Devices, Baku · Ableton and Max for Live are trademarks of their owners.</p>
</div></footer>
<script src="site.js?v=8" defer></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "cf95810eccca4ab9b03cb30883a72938"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""

def card(p):
    return f"""<a class="card" href="{p['slug']}.html"><img src="{p['card']}" width="864" height="1080" alt="AEQUUS {e(p['name'])}" loading="lazy"><div><span class="tags">{tag(p)}</span><h3>{e(p['name'])}</h3><p>{e(p['short'])}</p><span class="more">See details →</span></div></a>"""

def product_page(p):
    s = p["slug"]
    out = head(f"AEQUUS {p['name']} — {p['tagline'].rstrip('.')}", p["desc"], p["cover"]) + header("devices")
    m4l = M4L.get(s)
    sec_btn = f'<a class="btn g" href="{e(m4l)}">View on maxforlive.com</a>' if m4l else '<a class="btn g" href="#features">See features</a>'
    price_line = {"free": "Free download · Requires Ableton Live 12.2+ with Max for Live",
                  "pwyw": "Pay what you want, from $3 · Requires Ableton Live 12.2+ with Max for Live",
                  "dev": "In development · Follow @aequuscrew for the release"}[p["price"]]
    out += f"""<section class="phero"><div class="wrap">
 <div>
  <p class="crumb"><a href="index.html#devices">Devices</a> / {e(p['name'])}</p>
  <span class="tags">{tag(p)}</span>
  <h1>{p['word']}</h1>
  <p class="tagline">{e(p['tagline'])}</p>
  <p class="desc">{e(p['desc'])}</p>
  <div class="btns">{buy(p)}{sec_btn}</div>
  <p class="price">{price_line}</p>
 </div>
 <div class="shot"><img src="{p['cover']}" alt="AEQUUS {e(p['name'])} cover"></div>
</div></section>
<div class="wrap"><div class="facts">{''.join(f'<div><b>{e(k)}</b>{e(v)}</div>' for k, v in p['facts'])}</div></div>
"""
    vid = VIDEOS.get(s)
    if vid:
        out += f"""<section class="sec"><div class="wrap"><h2>See it in action</h2><p class="lead">A short walkthrough inside Ableton Live.</p>
<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{e(vid)}" title="AEQUUS {e(p['name'])} video" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div></div></section>
"""
    out += '<section class="sec" id="features"><div class="wrap"><h2>What it does</h2>'
    for i, (img, title, cap, text, bullets) in enumerate(p["features"]):
        ul = ("<ul>" + "".join(f"<li>{e(b)}</li>" for b in bullets) + "</ul>") if bullets else ""
        out += f"""<div class="feat{' rev' if i % 2 else ''}"><figure class="shot" style="margin:0"><img src="{img}" alt="{e(cap)}" loading="lazy"><figcaption>{e(cap)}</figcaption></figure>
<div class="ftext"><h3>{e(title)}</h3><p>{e(text)}</p>{ul}</div></div>
"""
    out += "</div></section>\n"
    if p["steps"]:
        out += '<section class="sec"><div class="wrap"><h2>How to use it</h2><p class="lead">Four steps from install to music.</p><ol class="steps">'
        out += "".join(f"<li><b>{e(t)}</b>{e(d)}</li>" for t, d in p["steps"]) + "</ol></div></section>\n"
    if p.get("roadmap"):
        out += '<section class="sec"><div class="wrap"><h2>Coming next</h2><p class="lead">What we are building into FLOW now.</p><ol class="steps road">'
        out += "".join(f"<li><b>{e(t)}</b>{e(d)}</li>" for t, d in p["roadmap"]) + "</ol></div></section>\n"
    if p["price"] != "dev":
        folder = "MIDI Tools / Max Transformations" if s == "quantize" else "Presets / MIDI Effects / Max MIDI Effect"
        rows = [("Format", f"Max for Live {p['kind']} (.amxd)"), ("Requires", "Ableton Live 12.2+, Suite or Standard with Max for Live"),
                ("Install to", f"User Library / {folder}"), ("Included", "English and Russian versions, fonts, preview, install guide"),
                ("Tested on", "Windows, Live 12.4 (macOS tested less)")]
    else:
        rows = p.get("details", [])
    if rows or p["faq"]:
        out += '<section class="sec"><div class="wrap"><h2>Details</h2><table>' + "".join(f"<tr><td>{e(a)}</td><td>{e(b)}</td></tr>" for a, b in rows) + "</table></div></section>\n"
        out += '<section class="sec" id="faq"><div class="wrap"><h2>Frequently asked questions</h2><p class="lead">Can&rsquo;t find your answer? Write to ' + MAIL + '.</p><div class="faq">' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in p["faq"]) + "</div></div></section>\n"
    out += '<section class="sec"><div class="wrap"><h2>Works well with</h2><p class="lead">AEQUUS devices work alone and even better together.</p><div class="grid rel">'
    out += "".join(card(BY[r]) for r in p["related"]) + "</div></div></section>\n"
    out += f"""<section class="cta"><div class="wrap"><h2>AEQUUS {e(p['name'])}</h2><p>{e(p['tagline'])}</p><div class="btns">{buy(p)}</div></div></section>
"""
    return out + reviews_block(s) + news_block() + FOOT

def index_page():
    out = head("AEQUUS Devices — music software for producers",
               "AEQUUS Devices makes music software for producers: devices for Ableton Live and more to come. By AEQUUS, a music collective from Baku.")
    out += header()
    out += f"""<style>
.hero{{padding:72px 0 56px;border-bottom:1px solid var(--line);background:radial-gradient(60% 80% at 85% 10%,rgba(2,151,222,.18),transparent 70%),radial-gradient(50% 70% at 5% 100%,rgba(252,115,77,.14),transparent 70%)}}
.hero .wrap{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:48px;align-items:center}}
@media(max-width:900px){{.hero .wrap{{grid-template-columns:minmax(0,1fr)}}}}
.hero h1{{font-size:clamp(38px,7vw,76px);line-height:1.02;margin:0 0 18px;letter-spacing:.04em}}
.hero h1 em{{font-style:normal;color:var(--orange)}}
.hero h1 span{{display:block;font:400 clamp(18px,2.2vw,24px)/1.4 "Exo 2",sans-serif;letter-spacing:.02em;color:var(--blue);margin-top:16px}}
.hero p{{max-width:52ch;color:var(--soft);margin:0 0 28px}}
.about{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:44px}}
@media(max-width:820px){{.about{{grid-template-columns:minmax(0,1fr)}}}}
.about p{{color:var(--soft);margin:0 0 16px;max-width:62ch}}
.logo{{font:400 clamp(22px,3vw,34px)/1.5 var(--mono);border:2px solid var(--ink);padding:18px 24px;display:inline-grid;gap:2px;justify-self:start;align-self:start}}
.logo span:nth-child(2){{color:var(--orange)}}.logo span:nth-child(3){{color:var(--blue)}}
</style>
<section class="hero" id="top"><div class="wrap">
 <div>
  <h1>AEQUUS <em>DEVICES</em><span>Music software for producers</span></h1>
  <p>Devices we built for our own sessions, starting with Max for Live for Ableton Live 12: quantize that keeps the groove human, chords that always fit, a bassline that follows them, and a groove box that thinks in feelings. They work alone and even better together.</p>
  <div class="btns"><a class="btn o" href="quantize-live.html">Get Quantize free</a><a class="btn g" href="#devices">See all devices</a></div>
 </div>
 <a href="quantize-live.html" class="shot"><img src="quantize-cover.jpg" width="1600" height="900" alt="AEQUUS Quantize Live and Quantize inside Ableton Live"></a>
</div></section>
<section class="sec" id="devices"><div class="wrap">
 <h2>The devices</h2>
 <p class="lead">Click a device to see what it does. Every device follows Live's own scale, and Chords sends its harmony to the others without any routing.</p>
 <div class="grid">{''.join(card(p) for p in PRODUCTS)}</div>
</div></section>
<section class="sec" id="about"><div class="wrap about">
 <div>
  <h2>Made by AEQUUS</h2>
  <p>AEQUUS Devices is the software side of AEQUUS, a music collective from Baku. We write deep, melodic, hypnotic music, and our tools grow out of our own sessions.</p>
  <p>Everything we make should feel quick and musical: fewer menus, more groove. Today that means devices for Ableton Live; plugins and more formats are on the way.</p>
 </div>
 {logo("big")}
</div></section>
"""
    return out + reviews_block() + news_block() + FOOT

def whatsnew_page():
    out = head("What's new — AEQUUS Devices", "Every AEQUUS release and update, newest first.") + header("new")
    out += '<section class="phero"><div class="wrap" style="display:block"><p class="crumb"><a href="index.html">AEQUUS Devices</a> / What\'s new</p><h1>WHAT\'S <em>NEW</em></h1><p class="tagline">Every release and update, newest first.</p><p class="desc">When a device shows an UPDATE badge, the details are here. Download the new version free with the link from your order email.</p></div></section>\n<section class="sec"><div class="wrap"><ol class="log">'
    for d, slug, name, ver, sub, items in CHANGELOG:
        import datetime
        dd = datetime.date.fromisoformat(d).strftime('%B %-d, %Y')
        soon = ' <span class="tag soon">COMING</span>' if d > datetime.date.today().isoformat() else ''
        out += f'<li><div class="logd">{dd}</div><div><h3><a href="{slug}.html">{e(name)}</a> <span class="ver">v{e(ver)}</span>{soon}</h3><p>{e(sub)}</p><ul>' + ''.join(f'<li>{e(x)}</li>' for x in items) + '</ul></div></li>'
    out += '</ol></div></section>\n'
    return out + news_block() + FOOT

if __name__ == "__main__":
    open("index.html", "w").write(index_page())
    for p in PRODUCTS:
        open(f"{p['slug']}.html", "w").write(product_page(p))
    open("whats-new.html", "w").write(whatsnew_page())
    print("built:", "whats-new.html", "index.html", *[p["slug"] + ".html" for p in PRODUCTS])
