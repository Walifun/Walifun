import re,sys,pathlib,urllib.request
html=pathlib.Path(sys.argv[1]).read_text(encoding="utf8") if len(sys.argv)>1 else urllib.request.urlopen("https://github.com/users/Walifun/contributions",timeout=30).read().decode()
days=sorted(re.findall(r'data-date="([\d-]+)"[^>]*data-level="(\d)"',html))
assert 360<=len(days)<=372
s=f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 212"><rect width="960" height="212" rx="18" fill="#101c33"/><g font-family="Segoe UI, sans-serif" fill="white"><text x="32" y="43" font-size="23" font-weight="600">GitHub Contributions</text><text x="928" y="42" text-anchor="end" font-size="17" fill="#a6c7ea">{days[0][0]}   /   {days[-1][0]}</text></g>"""
for i,(date,n) in enumerate(days):
 c=['#243552','#49689c','#71aef4','#ffb479','#ff9863'][int(n)]
 s+=f'<rect x="{32+i//7*17}" y="{68+i%7*17}" width="13" height="13" rx="3" fill="{c}"/>'
pathlib.Path("assets/calendar.svg").write_text(s+"</svg>",encoding="utf8")
print(len(days),days[-1])
