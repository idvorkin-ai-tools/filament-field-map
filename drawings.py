"""Hand-drawn SVGs. Each viewBox is 360 wide so 13px text stays readable on a phone."""


def fig(svg: str, caption: str) -> str:
    return f'<figure class="fig wide"><div class="media">{svg}</div><figcaption>{caption}</figcaption></figure>'


def _layers(x: int, y: int, w: int, n: int, h: int = 9) -> str:
    return "".join(
        f'<rect x="{x}" y="{y + i * (h + 1)}" width="{w}" height="{h}" rx="4" class="lay{i % 2}"/>' for i in range(n)
    )


def weak() -> str:
    upright = _layers(40, 58, 34, 12)
    flat = "".join(f'<rect x="214" y="{88 + i * 11}" width="112" height="9" rx="4" class="lay{i % 2}"/>' for i in range(4))
    svg = f'''<svg class="dg" viewBox="0 0 360 236" role="img" aria-label="Left: a post printed standing up, pushed sideways, snaps between two layers. Right: the same post printed lying down, pushed the same way, holds because the strands run its whole length.">
<text class="t-ink" x="14" y="22" font-size="14">Printed standing up</text><text class="t-ink" x="204" y="22" font-size="14">Printed lying down</text>
{upright}
<path class="ln-crit" d="M34 117 l10 -4 l8 6 l9 -6 l9 5 l10 -4"/>
<path class="ln-off" d="M150 66 H88"/><path class="ah-off" d="M80 66 l10 -5 v10 z"/>
<text class="t-off" x="94" y="56" font-size="13">push</text>
<text class="t-crit" x="86" y="121" font-size="13">snaps here</text>
{flat}
<path class="ln-off" d="M270 46 V76"/><path class="ah-off" d="M270 85 l-5 -10 h10 z"/>
<text class="t-off" x="278" y="64" font-size="13">push</text>
<text class="t-ok" x="214" y="152" font-size="13">strands run</text><text class="t-ok" x="214" y="168" font-size="13">the whole way</text>
<line class="ln" x1="14" y1="180" x2="150" y2="180"/><line class="ln" x1="204" y1="180" x2="340" y2="180"/>
<text class="t-mid" x="14" y="204" font-size="13">Force pulls layers apart</text><text class="t-mid" x="204" y="204" font-size="13">Force bends strands</text>
<text class="t-mid" x="14" y="222" font-size="13">PLA hook: 40 kg</text><text class="t-mid" x="204" y="222" font-size="13">PLA hook: 73 kg</text>
</svg>'''
    return fig(svg, "A print is a stack of thin layers. It breaks between them first. The kilograms are from "
                    '<a href="https://www.cnckitchen.com/blog/comparing-pla-petg-amp-asa-feat-prusament" target="_blank" rel="noopener">CNC Kitchen’s hook test</a>.')


def overhang() -> str:
    def stair(x: int, step: int, n: int) -> str:
        return "".join(f'<rect x="{x + i * step}" y="{150 - i * 12}" width="46" height="10" rx="4" class="lay{i % 2}"/>' for i in range(n))
    svg = f'''<svg class="dg" viewBox="0 0 360 226" role="img" aria-label="Three stacks of layers. The first leans a little and prints cleanly. The second leans a lot and droops. The third is held up by a support column in a different color.">
{stair(12, 5, 7)}{stair(118, 13, 5)}
<path class="ln-crit" d="M176 100 q14 4 22 24 M188 88 q22 6 30 34"/>
{stair(240, 13, 5)}
<g class="sup"><rect x="290" y="128" width="7" height="32"/><rect x="304" y="118" width="7" height="42"/><rect x="318" y="116" width="7" height="44"/><rect x="331" y="116" width="7" height="44"/></g>
<rect x="287" y="111" width="54" height="5" rx="2" class="iface"/>
<line class="ln" x1="8" y1="162" x2="352" y2="162"/>
<text class="t-ok" x="12" y="184" font-size="13">Small lean</text><text class="t-mid" x="12" y="202" font-size="13">holds itself</text>
<text class="t-crit" x="118" y="184" font-size="13">Big lean</text><text class="t-mid" x="118" y="202" font-size="13">droops</text>
<text class="t-def" x="240" y="184" font-size="13">Supported</text><text class="t-mid" x="240" y="202" font-size="13">peel off after</text>
<text class="t-ink" x="12" y="24" font-size="14">Each layer needs something under it</text>
<text class="t-def" x="222" y="52" font-size="13">thin interface</text><path class="ln-def" d="M318 58 L326 106"/>
</svg>'''
    return fig(svg, "Past about 45 degrees, most of each new line hangs in the air. The bright strip is the interface: the only part that needs the special filament.")


def silk() -> str:
    svg = '''<svg class="dg" viewBox="0 0 360 214" role="img" aria-label="Left: light hits a rough matte surface and scatters in every direction. Right: light hits a smooth silk surface and bounces off together, which the eye sees as shine.">
<text class="t-ink" x="14" y="22" font-size="14">Matte: rough skin</text><text class="t-ink" x="196" y="22" font-size="14">Silk: smooth skin</text>
<path class="mattef" d="M14 140 l8 -7 l7 6 l9 -9 l8 8 l9 -6 l7 7 l9 -9 l8 8 l8 -6 l9 7 l8 -8 l8 7 l8 -5 l8 6 l8 -6 V172 H14 Z"/>
<path class="silkf" d="M196 136 q74 -12 150 0 V172 H196 Z"/>
<path class="ln-off" d="M26 48 L62 124"/><path class="ln-off" d="M44 48 L80 124"/>
<path class="ln-dash" d="M62 124 L36 88 M62 124 L66 78 M62 124 L98 96 M80 124 L76 90 M80 124 L118 80 M80 124 L130 114"/>
<path class="ln-off" d="M212 48 L256 126"/><path class="ln-off" d="M230 48 L272 126"/>
<path class="ln-shine" d="M256 126 L300 48 M272 126 L318 48"/>
<path class="ah-off" d="M302 44 l-1 12 l-8 -5 z"/><path class="ah-off" d="M320 44 l-1 12 l-8 -5 z"/>
<text class="t-mid" x="14" y="192" font-size="13">Light scatters.</text><text class="t-mid" x="14" y="208" font-size="13">Lines disappear.</text>
<text class="t-mid" x="196" y="192" font-size="13">Light bounces together.</text><text class="t-mid" x="196" y="208" font-size="13">Every curve gleams.</text>
</svg>'''
    return fig(svg, "Same plastic underneath. The rubbery additive in silk leaves a smoother skin, and it also gets between the layers, which is why silk "
                    '<a href="https://magazine.raspberrypi.com/articles/silk-filament-printing" target="_blank" rel="noopener">loses strength</a>.')


def shore() -> str:
    def x(a: float) -> float:
        return 20 + a * 3.2
    ticks = "".join(f'<line class="ln" x1="{x(a)}" y1="112" x2="{x(a)}" y2="120"/><text class="t-dim" x="{x(a)}" y="136" font-size="12" text-anchor="middle">{a}</text>' for a in range(0, 101, 20))
    things = [(20, "rubber band", 92), (30, "gel insole", 70), (70, "shoe sole, tire tread", 92), (90, "shopping cart wheel", 48)]
    up = "".join(
        f'<line class="ln" x1="{x(a)}" y1="{y + 5}" x2="{x(a)}" y2="106"/><circle class="dotk" cx="{x(a)}" cy="106" r="4"/>'
        f'<text class="t-mid" x="{x(a) + (4 if a > 80 or a == 20 else 0)}" y="{y}" font-size="13" text-anchor="{"middle" if a == 30 else "end"}">{n}</text>'
        for a, n, y in things)
    tpu = [(85, "85A", 168), (90, "90A", 186), (95, "95A", 204)]
    down = "".join(f'<line class="ln-off" x1="{x(a)}" y1="124" x2="{x(a)}" y2="{y - 11}"/><text class="t-off" x="{x(a) - 6}" y="{y}" font-size="13" text-anchor="end">TPU {n}</text><circle class="doto" cx="{x(a)}" cy="{y - 5}" r="4"/>' for a, n, y in tpu)
    svg = f'''<svg class="dg" viewBox="0 0 360 236" role="img" aria-label="A hardness scale from 0 to 100 Shore A. Rubber band 20, gel insole 30, shoe sole and tire tread 70, shopping cart wheel 90. TPU 85A, 90A and 95A all sit near the hard end.">
<text class="t-ink" x="20" y="22" font-size="14">Shore A hardness: soft to hard</text>
<rect class="scale" x="20" y="108" width="320" height="8" rx="4"/>{ticks}{up}{down}
<text class="t-dim" x="20" y="226" font-size="12">TPU for AMS is off this chart: it uses the D scale.</text>
</svg>'''
    return fig(svg, 'Everyday values from <a href="https://www.xometry.com/resources/materials/shore-a-hardness-scale/" target="_blank" rel="noopener">Xometry</a>. '
                    "“Soft” TPU is harder than a shoe sole. It feels bendy because prints are thin and mostly hollow.")


def heat() -> str:
    def x(c: float) -> float:
        return 20 + (c - 20) * 3.2
    rows = [("PLA", 57), ("PETG", 71), ("ABS", 87), ("ASA", 100), ("PC", 117)]
    bars = "".join(f'<text class="t-ink" x="20" y="{70 + i * 34}" font-size="13">{n}</text><rect class="hb{i}" x="20" y="{75 + i * 34}" width="{(c - 20) * 3.2}" height="11" rx="5"/><text class="t-mid" x="{x(c) - 2}" y="{70 + i * 34}" font-size="13" text-anchor="end">{c} °C</text>' for i, (n, c) in enumerate(rows))
    svg = f'''<svg class="dg" viewBox="0 0 360 262" role="img" aria-label="Softening temperatures: PLA 57, PETG 71, ABS 87, ASA 100, PC 117 degrees Celsius. A car cabin parked in the sun averaged 47 and its dashboard 69, so PLA fails on a dashboard and PETG is marginal.">
<line class="ln-crit dash" x1="{x(47)}" y1="42" x2="{x(47)}" y2="234"/><line class="ln-crit dash" x1="{x(69)}" y1="42" x2="{x(69)}" y2="234"/>
<text class="t-crit" x="{x(47)}" y="18" font-size="13" text-anchor="middle">cabin</text><text class="t-crit" x="{x(47)}" y="34" font-size="13" text-anchor="middle">47 °C</text>
<text class="t-crit" x="{x(69)}" y="18" font-size="13" text-anchor="middle">dashboard</text><text class="t-crit" x="{x(69)}" y="34" font-size="13" text-anchor="middle">69 °C</text>
{bars}
<text class="t-dim" x="20" y="254" font-size="12">Where a loaded bar starts to bend (HDT, 0.45 MPa)</text>
</svg>'''
    return fig(svg, 'Bambu’s figures from its <a href="https://bambulab.com/en/filament/guide" target="_blank" rel="noopener">filament guide</a>. Car figures are averages after an hour in the sun on 100 °F-plus days in Arizona, from '
                    '<a href="https://news.asu.edu/20180516-discoveries-asu-study-hot-cars-can-hit-deadly-temperatures-within-one-hour" target="_blank" rel="noopener">an ASU study</a>.')


def food() -> str:
    lay = "".join(f'<rect x="30" y="{58 + i * 26}" width="140" height="25" rx="12" class="lay{i % 2}"/>' for i in range(4))
    germs = "".join(f'<circle class="germ" cx="{cx}" cy="{cy}" r="3.4"/>' for cx, cy in [(171, 84), (177, 82), (172, 110), (178, 111), (173, 136), (166, 83), (168, 137)])
    svg = f'''<svg class="dg" viewBox="0 0 360 190" role="img" aria-label="A close-up of a printed wall. The rounded layers leave grooves between them where crumbs and bacteria sit, out of reach of a sponge.">
<text class="t-ink" x="20" y="24" font-size="14">A printed wall, close up</text>{lay}{germs}
<path class="ln-def" d="M196 46 V166"/><text class="t-def" x="206" y="62" font-size="13">sponge slides past</text>
<path class="ln-crit" d="M250 112 H190"/><path class="ah-crit" d="M182 112 l10 -5 v10 z"/>
<text class="t-crit" x="206" y="134" font-size="13">food and germs</text><text class="t-crit" x="206" y="150" font-size="13">stay in the groove</text>
</svg>'''
    return fig(svg, "The plastic can be harmless and the shape still a problem.")


DRAW = {"silk": silk, "shore": shore, "overhang": overhang, "weak": weak, "heat": heat, "food": food}
