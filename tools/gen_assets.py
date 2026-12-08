"""Generate the SVG assets for the GitHub profile README (light and dark variants)."""
import io
import os
import sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

FONT = ("-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans KR', "
        "'Apple SD Gothic Neo', 'Malgun Gothic', Helvetica, Arial, sans-serif")

THEMES = {
    "light": dict(fg="#1f2328", muted="#59636e", accent="#0969da", line="#d1d9e0"),
    "dark": dict(fg="#f0f6fc", muted="#9198a1", accent="#4493f8", line="#3d444d"),
}


def write(name, body, w, h, label):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'role="img" aria-label="{label}" font-family="{FONT}">\n{body}\n</svg>\n')
    with io.open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)


# name header
for t, c in THEMES.items():
    body = (f'  <text x="0" y="36" font-size="34" font-weight="700" fill="{c["fg"]}">정지윤'
            f'<tspan dx="14" font-size="18" font-weight="400" fill="{c["muted"]}">Jiyoon Jung</tspan></text>\n'
            f'  <rect x="1" y="54" width="36" height="3" rx="1.5" fill="{c["accent"]}"/>')
    write(f"name-{t}.svg", body, 360, 60, "정지윤 Jiyoon Jung")

# contact button (one file for both themes)
write("btn-linkedin.svg",
      '  <rect width="104" height="34" rx="17" fill="#0969da"/>\n'
      '  <text x="52" y="22" text-anchor="middle" font-size="14" font-weight="600" fill="#ffffff">LinkedIn</text>',
      104, 34, "LinkedIn")

# tech stack chips
CHIPS = [("python", "Python", 78), ("c", "C", 46), ("javascript", "JavaScript", 104), ("sql", "SQL", 60)]
PAD = 6
for key, text, w in CHIPS:
    for t, c in THEMES.items():
        body = (f'  <rect x="0.5" y="0.5" width="{w - 1}" height="31" rx="15.5" fill="none" stroke="{c["line"]}"/>\n'
                f'  <text x="{w / 2}" y="21" text-anchor="middle" font-size="14" font-weight="500" fill="{c["fg"]}">{text}</text>')
        write(f"chip-{key}-{t}.svg", body, w + PAD, 32, text)

# project timeline rows, oldest first
PROJECTS = [
    ("2025", "3월", "윈도우 악성 프로그램 탐지 및 분석 연구", "화이트햇 스쿨 3기 팀 프로젝트"),
    ("", "6월", "MJSEC CTF 2025", "포렌식 문제 Happy_MJSEC 출제"),
    ("", "12월", "DJI-FlightRecord-Visualizer", "DJI Fly 비행 로그 복호화, 2D와 3D 비행 경로 시각화"),
    ("2026", "1월", "Telegram QR Login 아티팩트 분석", "MJSEC과 SCP 2026 세미나 발표"),
    ("", "7월", "ClaudeCodeChatParser", "Claude Code 대화 로그 포렌식 파서, BoB 15기 사전과제"),
    ("", "8월", "XFS Flare", "XFS 파일시스템 은닉 영역 탐지 CLI 도구, BoB 15기 팀 과제"),
]
W, H, RAIL, DOT_Y, TEXT_X = 600, 76, 128, 26, 156
for i, (year, month, title, desc) in enumerate(PROJECTS, 1):
    first, last = i == 1, i == len(PROJECTS)
    for t, c in THEMES.items():
        y1 = DOT_Y if first else 0
        y2 = DOT_Y if last else H
        parts = []
        if year:
            parts.append(f'  <text x="0" y="31" font-size="16" font-weight="700" fill="{c["fg"]}">{year}</text>')
        parts.append(f'  <text x="104" y="31" text-anchor="end" font-size="14" fill="{c["muted"]}">{month}</text>')
        if y1 != y2:
            parts.append(f'  <line x1="{RAIL}" y1="{y1}" x2="{RAIL}" y2="{y2}" stroke="{c["accent"]}" '
                         f'stroke-opacity="0.4" stroke-width="1.5"/>')
        parts.append(f'  <circle cx="{RAIL}" cy="{DOT_Y}" r="9" fill="{c["accent"]}" fill-opacity="0.15"/>')
        parts.append(f'  <circle cx="{RAIL}" cy="{DOT_Y}" r="4.5" fill="{c["accent"]}"/>')
        parts.append(f'  <text x="{TEXT_X}" y="31" font-size="16" font-weight="600" fill="{c["fg"]}">{title}</text>')
        parts.append(f'  <text x="{TEXT_X}" y="55" font-size="14" fill="{c["muted"]}">{desc}</text>')
        write(f"proj-{i}-{t}.svg", "\n".join(parts), W, H, f"{title}: {desc}")

print("files:", len(os.listdir(OUT)))
