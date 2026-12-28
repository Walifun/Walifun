import re,sys,pathlib,urllib.request
html=pathlib.Path(sys.argv[1]).read_text(encoding="utf8") if len(sys.argv)>1 else urllib.request.urlopen("https://github.com/users/Walifun/contributions",timeout=30).read().decode()
days=sorted(re.findall(r'data-date="([\d-]+)"[^>]*data-level="(\d)"',html))
assert 360<=len(days)<=372
s=f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 212"><rect width="960" height="212" rx="18" fill="#101c33"/><g font-family="Segoe UI, sans-serif" fill="white"><text x="32" y="43" font-size="23" font-weight="600">GitHub Contributions</text><text x="928" y="42" text-anchor="end" font-size="17" fill="#a6c7ea">{days[0][0]}   /   {days[-1][0]}</text></g>"""
# Follow each active column from the nearest end, passing every contribution.
route = [(-12, 3)]
eaten = {}
levels = {(i // 7, i % 7): int(n) for i, (_, n) in enumerate(days)}
for x in range(53):
    rows = [y for y in range(7) if levels.get((x, y))]
    if not rows and x % 6 == 3:
        rows = [1 if x % 12 == 3 else 5]
    if not rows:
        continue
    y = route[-1][1]
    if abs(rows[-1]-y) < abs(rows[0]-y):
        rows.reverse()
    for col in range(route[-1][0]+1, x+1):
        route.append((col, y))
    for target in rows:
        while y != target:
            y += 1 if target > y else -1
            route.append((x, y))
        if levels.get((x,y)):
            eaten[x,y] = len(route)-1
route.extend((x,route[-1][1]) for x in range(route[-1][0]+1,66))
assert len(eaten) == sum(bool(n) for n in levels.values())
steps = len(route)-1
tick = .105
duration = steps*tick
css = ['.snake{display:none}', '@media(prefers-reduced-motion:no-preference){',
       f'.snake{{display:inline;animation:travel {duration}s linear infinite}}',
       '@keyframes travel{']
for i,(x,y) in enumerate(route):
    css.append(f'{100*i/steps:.4f}%{{transform:translate({38+17*x}px,{74+17*y}px)}}')
css.append('}')
s += '<clipPath id="board"><rect x="27" y="62" width="906" height="130"/></clipPath>'
for (x,y),level in levels.items():
    pos = f'x="{32+x*17}" y="{68+y*17}" width="13" height="13" rx="3"'
    s += f'<rect {pos} fill="#243552"/>'
    if level:
        color = ['','#568fd2','#71caff','#ffb479','#ff9863'][level]
        i = eaten[x,y]
        css.append(f'.dot{i}{{animation:eat{i} {duration}s linear infinite}}'
                   f'@keyframes eat{i}{{0%,{100*i/steps:.4f}%{{opacity:1}}'
                   f'{100*(i+.25)/steps:.4f}%,98%{{opacity:0}}100%{{opacity:1}}}}')
        s += f'<rect class="dot{i}" {pos} fill="{color}"/>'
s += '<style>'+''.join(css)+'}</style><g clip-path="url(#board)">'
for i in range(9,-1,-1):
    size = min(16, 22-i*1.5)
    s += f'<g class="snake" style="animation-delay:{i*tick-duration:.4f}s">'
    if i:
        s += f'<rect x="{-size/2}" y="{-size/2}" width="{size}" height="{size}" rx="5" fill="#66e1ec" opacity="{1-i*.075}"/>'
    else:
        s += '<rect x="-10" y="-10" width="20" height="20" rx="7" fill="#ffb46c"/><circle cx="3" cy="-4" r="2" fill="#101c33"/><circle cx="3" cy="4" r="2" fill="#101c33"/>'
    s += '</g>'
pathlib.Path('assets/calendar.svg').write_text(s+'</g></svg>',encoding='utf8')
print(len(eaten), 'targets', duration, 'seconds')
