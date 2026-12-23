#!/usr/bin/env python3
"""Write every page of the site from content.py and drawings.py. Stdlib only.

    ./build.py      rewrites index.html, the topic pages, filaments/*.html and nav.js
"""

import html
import json
import re
from pathlib import Path

from content import AMS_LONG, FILAMENTS, PICKS, ROWS, SRC, TIER
from drawings import DRAW

ROOT = Path(__file__).parent
CHECKED = "22 December 2026"
HUB = "https://idvorkin-ai-tools.github.io"
BY_SLUG = {f["slug"]: f for f in FILAMENTS}
TOPICS = {"which-spool", "basics", "disagree", "index"}
LINK = re.compile(r"\[\[(.+?)\|(.+?)\]\]")


def href(target: str, depth: int) -> str:
    up = "../" * depth
    page, _, frag = target.partition("#")
    path = f"{page}.html" if page in TOPICS else f"filaments/{page}.html"
    assert page in TOPICS or page in BY_SLUG, target
    return up + path + (f"#{frag}" if frag else "")


def md(text: str, depth: int) -> str:
    def sub(m: re.Match[str]) -> str:
        label, key = m.groups()
        if key.startswith("@"):
            return f'<a href="{href(key[1:], depth)}">{label}</a>'
        return f'<a href="{html.escape(SRC[key][0])}" target="_blank" rel="noopener">{label}</a>'
    return LINK.sub(sub, text)


def spool(color: str, finish: str) -> str:
    return (f'<svg class="spool {finish}" viewBox="0 0 48 48" aria-hidden="true" style="--c:{color}">'
            '<circle class="rim" cx="24" cy="24" r="22"/><circle class="wound" cx="24" cy="24" r="17"/>'
            '<circle class="wind" cx="24" cy="24" r="13.5"/><circle class="hub" cx="24" cy="24" r="7"/>'
            '<path class="glint" d="M12 17 a14 14 0 0 1 9 -6"/></svg>')


def sources(keys: list[str], depth: int) -> str:
    items = "".join(f'<li><a href="{html.escape(SRC[k][0])}" target="_blank" rel="noopener">{SRC[k][1]}</a></li>' for k in keys)
    return f'<details class="srcs" id="sources"><summary>Sources ({len(keys)}), checked {CHECKED}</summary><ul>{items}</ul></details>'


def page(path: str, title: str, desc: str, eyebrow: str, right: str, body: str) -> None:
    depth = path.count("/")
    up = "../" * depth
    home = path == "index.html"
    full = "3D Printing Filaments, Explained" if home else f"{title} · 3D Printing Filaments"
    back = "" if home else f'\n  <a class="back" href="{up}index.html#filaments">All filaments</a>'
    out = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{full}</title>
<meta name="description" content="{html.escape(desc)}" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600;700&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="{up}paper.css" />
<link rel="stylesheet" href="{up}filament.css" />
</head>
<body>
<header class="bar"><div class="bar-in">
  <div class="brand"><span class="dot"></span>FILAMENTS</div>
  <a class="front-door" href="{HUB}/">&larr; Front Door</a>{back}
</div></header>
<main{' class="home"' if home else ''}>
  <div class="eyebrow"><span class="box wb mono">{eyebrow}</span><span class="mono">{right}</span></div>
{md(body, depth)}
</main>
<footer>
  An independent guide to filament for the Bambu Lab P2S. Not affiliated with Bambu Lab, and there are no affiliate links. Facts, prices and links checked {CHECKED}. Part of <a href="{HUB}/">the field maps</a>.
</footer>
<script src="{up}nav.js" defer></script>
{'<script src="picker.js" defer></script>' + chr(10) if home else ''}<script src="{HUB}/assets/annotate.js" defer></script>
<script src="{HUB}/assets/analytics.js" defer></script>
</body>
</html>
'''
    assert "[[" not in out and "{{" not in out, path
    dest = ROOT / path
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(out)


def bullets(items: list[str], cls: str) -> str:
    return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def filament(i: int, f: dict) -> None:
    label, why = TIER[f["tier"]]
    # pages that name the AMS above the setup table explain it there, by hand
    p2s = f["p2s"] if "Automatic Material System" in str(f) else f["p2s"] | {"AMS": f'{f["p2s"]["AMS"]} {AMS_LONG}'}
    rows = "".join(f'<div class="set"><dt>{k}</dt><dd>{v}</dd></div>' for k, v in p2s.items())
    nxt = FILAMENTS[(i + 1) % len(FILAMENTS)]
    fail, fix = f["fail"]
    good_pic = DRAW[f["svg"]]() if f.get("svg") else ""
    body = f'''  <div class="head">{spool(f["color"], f["finish"])}<h1>{f["name"]}</h1></div>
  <p class="one" id="one">{f["one"]}</p>
  <p class="meta"><span class="tier {f["tier"]}">{label}</span> <span class="why">{why}</span></p>
  <p class="price">[[{f["price"]}|{f["pricekey"]}]] <span>on Bambu’s US store, {CHECKED}. Sale prices were lower.</span></p>
  <div class="two"><section id="good"><h2>Good for</h2>{bullets(f["good"], "yes")}</section>
  <section id="bad"><h2>Bad for</h2>{bullets(f["bad"], "no")}</section></div>
  <h2 id="feel">What it feels like</h2>
  <p>{f["feel"]}</p>
  {good_pic}
  <h2 id="p2s">On your P2S</h2>
  <dl class="sets">{rows}</dl>
  <h2 id="fail">When it goes wrong</h2>
  <div class="fix"><p class="sym">{fail}</p><p>{fix}</p></div>
  <h2 id="first">A good first print</h2>
  <p>{f["first"]}</p>
  {f.get("extra", "")}
  {sources(f["src"], 1)}
  <p class="nextup">Next: [[{nxt["name"]}|@{nxt["slug"]}]] · [[Which one should I use?|@index#picker]]</p>'''
    page(f'filaments/{f["slug"]}.html', f["name"], re.sub(r"<[^>]+>", "", f["one"]), f["group"].upper(), f'{i + 1} of {len(FILAMENTS)}', body)


def picks() -> str:
    btns = "".join(f'<button type="button" data-pick="{p["id"]}" aria-controls="ans-{p["id"]}" aria-pressed="false">{p["label"]}</button>' for p in PICKS)

    def dot(slug: str) -> str:
        f = BY_SLUG.get(slug)
        return spool(f["color"], f["finish"]) if f else '<span class="noprint" aria-hidden="true">!</span>'
    answers = "".join(f'''<div class="ans" id="ans-{p["id"]}"><p class="q">{p["label"]}</p>
<div class="main">{dot(p["a"])}<div><p class="use"><a href="{href(p["a"], 0)}">{p["an"]}</a></p><p>{p["why"]}</p></div></div>
<div class="alt"><span class="k">Backup</span><p><a href="{href(p["b"], 0)}">{p["bn"]}</a>. {p["bwhy"]}</p></div></div>''' for p in PICKS)
    return f'<div class="picker" id="pick-app"><div class="btns" role="group" aria-label="What are you making?">{btns}</div><div class="answers" aria-live="polite">{answers}</div></div>'


HEADS = ["Filament", "Strength", "Bend", "Softens at", "Ease", "Looks", "Price per kg", "Dry it first?", "Fumes"]


def table() -> str:
    head = "".join(f"<th>{h}</th>" for h in HEADS)
    body = ""
    for r in ROWS:
        cells = "".join(f'<td data-l="{h}">{c}</td>' for h, c in zip(HEADS[1:], r[2:], strict=True))
        body += f'<tr><td><a href="{href(r[1], 0)}">{r[0]}</a></td>{cells}</tr>'
    btns = "".join(f'<button type="button" data-col="{i}" aria-pressed="false">{h}</button>' for i, h in enumerate(HEADS) if i)
    return f'<div class="by" role="group" aria-label="Compare by">{btns}</div><table class="cmp fil" id="cmp"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def cards(group: str) -> str:
    out = ""
    for f in FILAMENTS:
        if f["group"] != group:
            continue
        out += (f'<a class="fcard" href="filaments/{f["slug"]}.html">{spool(f["color"], f["finish"])}<span class="tx"><b>{f["name"]}</b>'
                f'<span class="d">{f["card"]}</span><span class="tier {f["tier"]}">{TIER[f["tier"]][0]}</span></span></a>')
    return f'<div class="fcards">{out}</div>'


def home() -> None:
    body = f'''  <h1>3D printing filaments, explained</h1>
  <p class="lead">What each spool is for, how to set it up on a Bambu Lab P2S, and which ones to leave for later.</p>

  <section id="picker"><h2>Which one should I use?</h2>
  <p class="hint">What are you making?</p>
  {picks()}
  <p class="note">{AMS_LONG}</p></section>

  <section id="compare"><h2>Side by side</h2>
  <p>Bambu’s own filaments and its own test numbers, so they compare fairly with each other. Strength is how hard a flat-printed bar resists bending. “Softens at” is where a loaded bar starts to sag.</p>
  {table()}
  <p class="note">Numbers: [[Bambu’s filament guide|guide]]. Prices: list price for one spool on Bambu’s US store, {CHECKED}; a holiday sale was running and most were cheaper. Bend, ease and looks are our summary. “Low” fumes isn’t zero: [[see fumes|@basics#fumes]]. Bambu doesn’t publish a heat figure for TPU.</p></section>

  <section id="filaments"><h2>The ones you have or likely have</h2>
  <p>Not sure what’s on your spool, or what “soft PLA” is? [[Read the label|@which-spool]].</p>
  {cards("Have or likely have")}
  <h2 id="explore">Worth exploring</h2>
  <p>PETG first. After that, follow whatever you want to make.</p>
  {cards("Worth exploring")}</section>

  <section id="more"><h2>Worth ten minutes</h2>
  <div class="fcards">
  <a class="fcard plain" href="{HUB}/3d-printing-field-map/"><span class="tx"><b>3D printing, explained</b><span class="d">The sister site: the printer’s parts, supports, layers, first layers, failures, colors and care.</span></span></a>
  <a class="fcard plain" href="basics.html"><span class="tx"><b>The basics that decide everything</b><span class="d">What an AMS is, drying, heat, weak layers, plates and glue, fumes, food.</span></span></a>
  <a class="fcard plain" href="which-spool.html"><span class="tx"><b>Which spool do I have?</b><span class="d">Reading the label, “soft PLA”, and what Bambu’s starter packs hold.</span></span></a>
  <a class="fcard plain" href="disagree.html"><span class="tx"><b>Where the sources disagree</b><span class="d">Bambu against Bambu, and makers against testers.</span></span></a>
  </div></section>'''
    page("index.html", "Home", "Pick the right 3D printing filament for a Bambu Lab P2S: a quick picker, a comparison table and a short page on each kind.", "3D PRINTING FILAMENTS", "for the Bambu Lab P2S", body)


def which_spool() -> None:
    body = f'''  <h1>Which spool do I have?</h1>
  <p class="one">The label settles it. Look for three things: the word after “PLA”, a number with an A or a D, and the nozzle temperature.</p>

  <h2 id="soft">“Soft PLA” can mean three things</h2>
  <p>Bambu doesn’t sell anything by that name. If that’s how you remember the spool, it’s probably one of these.</p>
  <div class="cases">
  <div class="case"><h3>It says “Matte”</h3><p>Then it only <b>looks</b> soft. [[PLA Matte|@pla-matte]] is hard and snaps like other PLA. Bambu’s shop even sells it as a palette of [[“soft, subtle colors”|s-matte]].</p></div>
  <div class="case"><h3>It says “TPU”, or has a number like 95A</h3><p>Then it’s rubbery plastic, not PLA. 85A, 90A and 95A go on the [[TPU page|@tpu]]. “TPU for AMS” has [[its own page|@tpu-for-ams]], because it feeds differently. {AMS_LONG}</p></div>
  <div class="case"><h3>It says “Soft PLA”, “Flex PLA” or “Flexible PLA”</h3><p>Then it’s the real thing: PLA with [[plasticizer mixed in|a3soft]]. Other brands make it. It bends like a firm TPU, prints at about 190 to 220 °C, and softens at an even lower temperature than normal PLA. Print it slowly from the spool holder, not the AMS, and dry it first.</p></div>
  </div>
  <p><b>No label?</b> Bend a loose end of filament. Matte and Basic PLA are stiff and snap. Real soft PLA and TPU bend right over and spring back. “TPU for AMS” is in between: stiff, but it won’t snap.</p>
  <p class="note">The bend test is a rule of thumb. If you still can’t tell the last two apart, start with the lower temperature on your best guess.</p>

  <h2 id="label">What the rest of the label tells you</h2>
  <dl class="sets">
  <div class="set"><dt>Name</dt><dd>Match it to the preset in Bambu Studio. Bambu’s spools carry a chip, so the AMS [[fills this in for you|pla]]. Other brands don’t.</dd></div>
  <div class="set"><dt>Nozzle °C</dt><dd>PLA sits near 190 to 230, PETG 230 to 260, ABS and ASA 240 to 280 ([[guide|guide]]). A range that doesn’t fit the name is a warning sign.</dd></div>
  <div class="set"><dt>1.75 mm</dt><dd>The size the P2S takes. Bambu’s softest TPU, 75A, is [[2.85 mm and won’t fit|tpu]].</dd></div>
  <div class="set"><dt>CF, GF</dt><dd>Carbon or glass fiber inside. Hardened nozzle only. The P2S [[has one|faq]].</dd></div>
  <div class="set"><dt>Refill</dt><dd>No spool. It has to go onto a [[reusable spool|s-basic]] first.</dd></div>
  </dl>

  <h2 id="starter">What’s in Bambu’s starter packs</h2>
  <p>This is what Bambu’s US store listed on {CHECKED}. Packs change, so it may not match one bought earlier. Check your spools, not this list.</p>
  <dl class="sets">
  <div class="set"><dt>PLA Basic Starter Classic Pack</dt><dd>Four 1 kg spools, all [[PLA Basic|@pla-basic]]: green, white, gray and black. [[$46.76 on sale|s-starter]].</dd></div>
  <div class="set"><dt>PLA Basic Color Trial Set</dt><dd>Twelve 250 g spools, all PLA Basic, in twelve colors on paper spools. [[$37.99 on sale|s-trial]]. In an AMS they need reusable spools.</dd></div>
  <div class="set"><dt>Filament Swatches</dt><dd>Small printed chips to look at, not filament. [[Being discontinued|s-swatch]].</dd></div>
  <div class="set"><dt>In the P2S box</dt><dd>Some white PLA. Accounts differ on how much: [[Tom’s Hardware|toms]] got a 0.5 kg spool with its review unit, while an owner on [[Bambu’s forum|forum250]] describes about 20 g with new printers. Bambu’s [[own box list|s-p2s]] doesn’t mention filament.</dd></div>
  </dl>
  <p>Both packs are PLA Basic only. We found no current US pack that mixes in Silk, Matte or TPU.</p>
  {sources(["a3soft", "pla", "guide", "tpu", "faq", "s-matte", "s-basic", "s-starter", "s-trial", "s-swatch", "s-p2s", "toms", "forum250"], 0)}'''
    page("which-spool.html", "Which spool do I have?", "How to tell matte PLA, soft PLA and TPU apart from the label, and what Bambu's starter packs contain.", "START HERE", "reading the label", body)


def basics() -> None:
    body = f'''  <h1>The basics that decide everything</h1>
  <p class="one">Seven ideas explain most good prints and most failures.</p>
  <p class="jump">[[The AMS|@basics#ams]] · [[Dry|@basics#drying]] · [[Heat|@basics#heat]] · [[Layers|@basics#layers]] · [[Plates|@basics#plates]] · [[Fumes|@basics#fumes]] · [[Food|@basics#food]]</p>

  <h2 id="ams">The AMS is the box that feeds the spools</h2>
  <p>AMS stands for [[Automatic Material System|amsname]]. It’s [[the box that holds up to four spools|ams]] and feeds them to the printer. It swaps from one to another in the middle of a print, so one model can have several colors or a second plastic for its supports.</p>
  <dl class="sets">
  <div class="set"><dt>AMS</dt><dd>The first version. Four spools.</dd></div>
  <div class="set"><dt>AMS 2 Pro</dt><dd>The newer one, and the one in the P2S Combo. Four spools, and it can also [[dry them, up to 65&nbsp;°C|ams2]].</dd></div>
  <div class="set"><dt>AMS HT</dt><dd>Holds one spool and dries it hotter, [[up to 85&nbsp;°C|dry]].</dd></div>
  <div class="set"><dt>AMS lite</dt><dd>Open arms, for Bambu’s A series. It doesn’t fit a P2S.</dd></div>
  </dl>
  <p>No AMS, or a spool it can’t feed? The <b>spool holder</b> on the outside of the printer takes one spool at a time.</p>

  <h2 id="drying">Wet filament prints badly</h2>
  <p>Plastic soaks up water from the air. In the nozzle that water turns to steam. You hear popping, you see hairs and bubbles, and the layers [[hold together less well|dry]].</p>
  <dl class="sets">
  <div class="set"><dt>Rarely needs it</dt><dd>PLA Basic, Matte, Tough+, Marble. Dry them if they start to string.</dd></div>
  <div class="set"><dt>Dry before printing</dt><dd>PETG, Silk, Aero, ASA, ABS.</dd></div>
  <div class="set"><dt>Always, and keep dry</dt><dd>TPU, PLA Wood, PVA, nylon, polycarbonate.</dd></div>
  </dl>
  <p><b>How:</b> an AMS 2 Pro dries at up to 65 °C, enough for PLA and PETG and [[marginal for TPU and up|dry]]. On a P2S the printer [[can’t print while it powers the dryer|dry]], unless you buy the extra power adapter. You can also dry a spool on the heated plate, under its cardboard box, and flip it every six hours. Kitchen ovens overshoot; we’d skip them.</p>
  <p><b>Mind the mix:</b> take PLA and TPU out of the AMS before you dry PETG or anything hotter. That heat [[softens them on the spool|dry]].</p>
  <p><b>Storage:</b> a sealed bag or box with a fresh packet of desiccant. For TPU, Bambu says [[below 20% humidity|tpu]].</p>

  <h2 id="heat">Why PLA sags in a car</h2>
  <p>These plastics don’t wait until they melt. Well below that is a temperature where they turn from hard to leathery. It’s called the <b>glass transition</b>. Think of a chocolate bar in a warm pocket: not liquid, but no longer a bar. For PLA Basic it’s [[60 °C|tdspla]]. For PETG Basic it’s [[69 °C|tdspetg]].</p>
  {DRAW["heat"]()}
  <p>A dashboard in full sun can pass PLA’s limit and reach PETG’s. Even the air in the cabin comes close to PLA’s limit, and a part under load creeps before it gets there. Use [[ASA|@asa-abs]] for cars. Testers get slightly higher numbers than Bambu, about [[60 °C for PLA, 80 for PETG and 110 for ASA|cnc3]], but the order never changes.</p>

  <h2 id="layers">Layers are the weak direction</h2>
  <p>Think of a print as a stack of paper glued together. It’s hard to tear the sheets and easy to peel them apart.</p>
  {DRAW["weak"]()}
  <p>So turn the model before you change the plastic. Lay hooks and brackets on their side. If a figure’s tail has to stand up, add walls or use [[PLA Tough+|@pla-tough]].</p>
  <p>Direction matters for gaps too. Each layer needs something beneath it. If it has nothing, add [[supports|@supports]].</p>

  <h2 id="plates">Plates and glue</h2>
  <p>Your P2S comes with a <b>textured PEI plate</b>. It holds PLA, PETG and TPU with no glue. Glue does two different jobs, and it helps to know which you need:</p>
  <ul>
  <li><b>To hold on:</b> ASA, ABS, nylon, polycarbonate. They shrink and lift, so glue is [[required|guide]].</li>
  <li><b>To let go:</b> PETG and TPU on a <b>smooth</b> PEI plate. They can bond so hard that they [[tear the surface|plates]].</li>
  </ul>
  <p>The <b>Cool Plate SuperTack</b> is for [[PLA and PETG only|plates]]. Never TPU.</p>
  <p>When prints stop sticking, wash the plate with dish soap and hot water before you try glue. No [[acetone|table]]. Let it cool before you flex a print off.</p>

  <h2 id="fumes">Fumes, in plain words</h2>
  <p>All melted plastic gives off tiny particles and some vapor. How much depends mostly on the plastic.</p>
  <ul>
  <li><b>PLA is among the lower ones, not zero.</b> Across published tests, particle counts averaged about [[65,000 per cm³ for PLA and 301,000 for ABS|byrley]]. Results vary a lot between brands, and [[even between colors|niosh]].</li>
  <li><b>ABS and ASA release styrene.</b> Bambu’s own warning says it [[can cause dizziness or nausea|abs]]. Take it seriously.</li>
  <li><b>PETG and nylon:</b> one study measured vapors [[more than ten times lower than ABS|vocs]]. An earlier one found nylon-type filaments giving off up to [[180 µg a minute of caprolactam|azimi]]. Studies disagree, so ventilate for nylon.</li>
  </ul>
  <p><b>What isn’t known:</b> the US EPA says there are few studies of health effects, all of them on adults. It notes that [[children may be more vulnerable|epa]]. That’s a reason for care. It isn’t proof of harm.</p>
  <p><b>What to do:</b> the advice from [[NIOSH|niosh]], the US workplace-safety institute, fits a home too.</p>
  <ul>
  <li>Print PLA when PLA will do.</li>
  <li>Keep the printer out of bedrooms, and out of rooms where people sit for hours.</li>
  <li>Open a window, or run a HEPA purifier next to it.</li>
  <li>Don’t stand over it. Start the print, check the first layer, then leave.</li>
  <li>After ABS or ASA, wait about 20 minutes before you open the door.</li>
  </ul>
  <p>The P2S has a carbon filter, and Bambu says it [[handles vapors and particles|faq]]. Carbon is good at smells and vapors. Fine particles are usually a job for a HEPA filter, so don’t count on it alone. Some Bambu PLA and PETG Basic is certified as [[low-emission under UL 2904|s-basic]]. That’s a useful sign, measured under test-chamber conditions.</p>
  <p><b>Fibers and dust:</b> wear gloves with [[carbon-fiber|@carbon-fiber]] prints, and sand anything wet or outdoors.</p>

  <h2 id="food">“Food safe” is about the print, not the plastic</h2>
  {DRAW["food"]()}
  <p>PLA and PETG as raw plastics are widely used with food. The trouble comes after: dyes and additives, whatever else has been through the nozzle, and the grooves between layers. Lab work confirms that bacteria [[settle on printed PLA|biofilm]], more or less depending on the surface. Prusa [[advises against any printed dishes|prupla]] unless they’re sealed with a food-safe coating.</p>
  <p>Bambu says its PLA is [[not food-contact grade, except PLA Pure|pla]]. PLA Pure passed an EU food-contact test on printed samples. Even so, Bambu says the result can change with [[your printer and how you use it|plapure]].</p>
  <p>Dishwashers don’t rescue it. In one study a dishwasher cleaned printed PETG better than hand washing, but it also [[changed the part’s strength|dish]]. PLA would simply warp.</p>
  <p><b>Our rule:</b> print the holder, not the bowl. A cookie cutter used once on cold dough and thrown away is a small risk. A mug isn’t worth it.</p>
  {sources(["ams", "amsname", "ams2", "dry", "tpu", "guide", "tdspla", "tdspetg", "cnc3", "asu", "plates", "table", "byrley", "azimi", "vocs", "epa", "niosh", "abs", "faq", "s-basic", "biofilm", "dish", "prupla", "prufood", "pla", "plapure"], 0)}'''
    page("basics.html", "The basics that decide everything", "What an AMS is, drying, heat, weak layers, plates and glue, fumes and food contact for 3D printing, in plain words.", "THE BASICS", "seven ideas", body)


def disagree() -> None:
    rows = [
        ("Door open or closed for PLA?",
         "Bambu’s [[general table|table]] says to open the door or lift the lid once the plate is above 45 °C, and the P2S preset uses 55. Bambu’s [[P2S FAQ|faq]] says that isn’t needed below 30 °C room temperature, because the P2S pulls in outside air.",
         "Closed, unless the room is hot. The FAQ is about this printer; the table covers all of them. Open it for the [[PLA/PETG support trick|@supports]], where Bambu names the P2S."),
        ("How hard is TPU for AMS?", "(AMS is the Automatic Material System, the box that holds up to four spools and feeds them to the printer.) Bambu’s [[guide|guide]] says 63D. Its [[shop|s-tpuams]] says 68D.", "Either way it’s stiff. Don’t buy it to squeeze."),
        ("Can Silk+ go on a Cool Plate SuperTack?", "The [[guide|guide]] lists a temperature for it and the P2S preset has one. The [[shop page|s-silk]] says not compatible, and the [[PLA guide|pla]] says not recommended.", "Use textured PEI."),
        ("Can PLA Glow use the AMS and a stainless nozzle?", "AMS: [[not recommended|table]], or [[fine with faster wear|s-glow]]. Nozzle: the [[guide|guide]] allows stainless; the [[PLA guide|pla]] demands hardened steel.", "Spool holder and hardened steel. The P2S has both."),
        ("Do I need to dry PLA?", "“[[Optional|guide]]”, “[[recommended|dry]]” and “[[usually less often|pla]]”, all from Bambu.", "Print first. Dry it if it strings."),
        ("Does TPU need glue on a smooth plate?", "Bambu’s [[guide|guide]] says no glue. Its [[plates page|plates]] says glue for everything but PLA, and so does [[Prusa|pruflex]].", "Use glue on smooth PEI. None on textured."),
        ("Is PLA or PETG stronger for a hook?", "In [[CNC Kitchen’s test|cnc3]] plain PLA held more: 73 kg against 55. But the PLA broke suddenly, and the PETG stretched.", "PETG for things you hang and forget. PLA if it has to stay stiff and cool."),
        ("Is tough PLA stronger?", "Bambu shows [[more impact strength and better layers|s-tough]]. [[CNC Kitchen|cncplus]], testing another brand, found less pulling strength and stiffness.", "Both are right. Tougher means it survives a drop, not that it holds more."),
        ("What temperature does each plastic soften at?", "Bambu says [[57, 71 and 100 °C|guide]] for PLA, PETG and ASA. [[CNC Kitchen|cnc3]] saw 60, 80 and 110 with another maker’s filament and a different load.", "Plan on the lower numbers."),
        ("Does nylon give off caprolactam?", "[[Yes, up to 180 µg a minute|azimi]], said a 2016 study of nylon-type filaments. A [[2022 study|vocs]] measured nylon vapors more than ten times below ABS.", "Ventilate anyway."),
        ("How much filament comes with a P2S?", "[[Tom’s Hardware|toms]] received 0.5 kg. A [[forum post|forum250]] says about 20 g. Bambu’s [[box list|s-p2s]] doesn’t say.", "Buy a spool of PLA Basic with the printer."),
    ]
    cards_ = "".join(f'<div class="dis"><h2>{q}</h2><p>{a}</p><p class="go"><b>What we’d do:</b> {b}</p></div>' for q, a, b in rows)
    body = f'''  <h1>Where the sources disagree</h1>
  <p class="one">Bambu’s pages sometimes contradict each other, and testers don’t always match makers. Here’s each conflict we found, and which way we’d go.</p>
  {cards_}
  {sources(["table", "faq", "guide", "pla", "dry", "plates", "s-tpuams", "s-silk", "s-glow", "s-tough", "s-p2s", "presets", "pruflex", "cnc3", "cncplus", "azimi", "vocs", "toms", "forum250"], 0)}'''
    page("disagree.html", "Where the sources disagree", "Conflicts between Bambu's own pages, and between makers and testers, with a pick for each.", "FINE PRINT", f"{len(rows)} conflicts", body)


def nav() -> None:
    groups: list = [["Start here", [["index.html", "Home · which one should I use?"], ["which-spool.html", "Which spool do I have?"], ["basics.html", "The basics that decide everything"]]]]
    for g in ("Have or likely have", "Worth exploring"):
        groups.append([g, [[f'filaments/{f["slug"]}.html', f["name"]] for f in FILAMENTS if f["group"] == g]])
    groups.append(["Fine print", [["disagree.html", "Where the sources disagree"]]])
    p = ROOT / "nav.js"
    src = p.read_text()
    new = re.sub(r"  var PAGES = .*?;\n", lambda _: f"  var PAGES = {json.dumps(groups, ensure_ascii=False)};\n", src, count=1, flags=re.S)
    p.write_text(new)


if __name__ == "__main__":
    home()
    which_spool()
    basics()
    disagree()
    for n, fil in enumerate(FILAMENTS):
        filament(n, fil)
    nav()
    print(f"wrote {4 + len(FILAMENTS)} pages")
