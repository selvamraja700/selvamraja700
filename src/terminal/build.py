"""Regenerate both README terminal assets with Python 3, from any directory."""

from pathlib import Path
from html import escape
from xml.etree import ElementTree

ASSETS = Path(__file__).resolve().parents[2] / "assets"
DURATION = 18
MINT, CYAN, VIOLET = "#7EE787", "#79C0FF", "#BC8CFF"
WHITE, GRAY = "#E6EDF3", "#A8B5C7"


def pct(seconds):
    return f"{seconds * 100 / DURATION:.3f}%"


def penguin():
    # Half-sprite mirrored around the beak. Each cell is five SVG units.
    rows = [
        ".........ccc",
        ".......ccbbb",
        "......cbbbbb",
        "......cbbbbb",
        ".....cbbwwwb",
        ".....cbwwwww",
        ".....cbwwbbw",
        ".....cbwwbby",
        ".....cbbwyya",
        ".....cbbbaya",
        "....cbbbwwaa",
        "....cbbwwwww",
        "...cbbwwwwww",
        "..cbbbwwwwww",
        "..cbbwswwwww",
        ".cbbbswwwwww",
        ".cbbbswwwwww",
        ".cbbbswwwwww",
        "..cbyysswwww",
        "...yyyyyswww",
        "..ayyyyyysss",
        ".ayyyyyyyabb",
        "..aaaaaaabbb",
    ]
    colors = dict(c="#79C0FF", b="#243456", w="#F0F6FC", s="#B9D8F3",
                  y="#FFCC59", a="#ED8B39")
    parts = ['<g transform="translate(21 149) scale(5)" shape-rendering="crispEdges">']
    for code, color in colors.items():
        path = "".join(f"M{x} {y}h1v1h-1z" for y, row in enumerate(rows)
                       for x, cell in enumerate(row + row[::-1]) if cell == code)
        parts.append(f'<path fill="{color}" d="{path}"/>')
    return "".join(parts) + "</g>"


def render(animated):
    css = []
    body = []

    def rule(name, frames):
        if not animated:
            return ""
        css.append(f"@keyframes {name} {{{frames}}}")
        css.append(f".{name} {{animation:{name} {DURATION}s linear infinite}}")
        return f' class="{name}"'

    def reveal(name, time):
        return rule(name, f"0%,{pct(time)}{{opacity:0}} {pct(time+.12)},100%{{opacity:1}}")

    def label(x, y, content, color=WHITE, attrs=""):
        if x != 320:
            attrs += f' textLength="{12.65*len(content):.2f}" lengthAdjust="spacingAndGlyphs"'
        body.append(f'<text x="{x}" y="{y}" fill="{color}"{attrs}>{escape(content)}</text>')

    def cursor(x, y, attrs=""):
        body.append(f'<rect x="{x}" y="{y-16}" width="11" height="20" fill="{MINT}"{attrs}/>')

    def command(y, name, time):
        body.append(f'<g{reveal("prompt"+str(y), time)}>')
        label(22, y, "selvam@linux", MINT)
        label(174, y, ":~", CYAN)
        label(200, y, "$")
        if animated:
            start = time + .32
            end = start + .077 * len(name)
            chars = []
            for i, ch in enumerate(name):
                at = pct(start + .077 * (i+1))
                attr = rule(f"c{y}x{i}", f"0%{{opacity:0;animation-timing-function:step-end}} {at},100%{{opacity:1}}")
                chars.append(f'<tspan x="{226+i*12.65:.2f}"{attr}>{ch}</tspan>')
            body.append(f'<text y="{y}">{"".join(chars)}</text>')
            move = (f"0%,{pct(start)}{{transform:translateX(0);animation-timing-function:steps({len(name)})}}"
                    f"{pct(end)},{pct(end+.16)}{{transform:translateX({len(name)*12.65}px);opacity:1}}"
                    f"{pct(end+.17)},100%{{opacity:0}}")
            # Non-animating SVG viewers should show only the final cursor.
            cursor(226, y, ' opacity="0"' + rule(f"caret{y}", "0%{opacity:1}" + move))
        else:
            label(226, y, name)
        body.append('</g>')

    window = rule("window", "0%,100%{opacity:0} 1%,98%{opacity:1}")
    body.append(f'<g{window}>')
    body.append('<rect x=".75" y=".75" width="638.5" height="411.5" rx="13" fill="#10151D" stroke="#30363D" stroke-width="1.5"/>')
    body.append('<path d="M2 39V14Q2 2 14 2H626Q638 2 638 14V39Z" fill="#161B22"/>')
    body.append('<path d="M1 39H639" stroke="#30363D"/>')
    for x, color in zip([23, 42, 61], ["#ff726c", "#f2c15b", "#63cf82"]):
        body.append(f'<circle cx="{x}" cy="20" r="5.3" fill="{color}"/>')
    label(320, 26, "selvam@linux", GRAY, ' text-anchor="middle" font-size="17"')
    command(69, "whoami", .22)
    label(22, 96, "Selvam", CYAN, reveal("identity", 1.24))
    command(131, "fastfetch", 1.55)
    body.append(f'<g{reveal("fetch",2.84)}>')
    # Pixel penguin, aligned to the five fastfetch rows.
    body.append(penguin())
    for index, (key, val) in enumerate([
        ("Focus", "AI & software engineering"),
        ("Build", "REST APIs, browser extensions"),
        ("Code", "Python, Java, SQL"),
        ("Tools", "Linux, Git, GitHub"),
        ("Home", "Tamil Nadu, India"),
    ]):
        y = 162 + index * 25
        label(166, y, key, VIOLET)
        label(245, y, val)
    body.append('</g>')
    command(299, "cat interests.txt", 3.35)
    body.append(f'<g{reveal("interests",5.24)}>')
    for i, line in enumerate(["AI agents, tool calling, RAG, MCP", "Machine learning, automation, system design"]):
        label(22, 327+i*26, ">", CYAN)
        label(48, 327+i*26, line)
    body.append('</g>')
    body.append(f'<g{reveal("ready",5.65)}>')
    label(22, 388, "selvam@linux", MINT)
    label(174, 388, ":~", CYAN)
    label(200, 388, "$")
    if animated:
        css.append('@keyframes blink {50%{opacity:0}} .blink{animation:blink 1s step-end infinite}')
    cursor(226, 388, ' class="blink"' if animated else "")
    body.append('</g></g>')
    if animated:
        css.append('@media (prefers-reduced-motion:reduce){*{animation:none!important}.caret69,.caret131,.caret299{display:none}}')
    output = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 413" width="640" height="413" role="img" aria-labelledby="title desc" font-family="DejaVu Sans Mono, Consolas, monospace" font-size="21" fill="#E6EDF3">',
        '<title id="title">Selvam’s Linux terminal</title>',
        '<desc id="desc">Linux penguin beside the fastfetch output. Selvam, AI and software engineer in Tamil Nadu, India. Builds REST APIs and browser extensions. Python, Java, SQL, Linux, Git and GitHub. Interested in AI agents, tool calling, RAG, MCP, automation, machine learning and system design.</desc>',
    ]
    if css:
        output += ['<style>', *css, '</style>']
    svg = "\n".join([*output, *body, "</svg>", ""])
    ElementTree.fromstring(svg)
    return svg


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    for motion, filename in [(True, "terminal.svg"), (False, "terminal-static.svg")]:
        (ASSETS / filename).write_bytes(render(motion).encode())
