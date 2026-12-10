import json,os,pathlib,urllib.request,html,datetime
out=pathlib.Path('dist-intelligence');out.mkdir(exist_ok=True)
headers={'User-Agent':'YBTech7-Public-Portfolio'}
if os.getenv('GITHUB_TOKEN'):headers['Authorization']='Bearer '+os.environ['GITHUB_TOKEN']
with urllib.request.urlopen(urllib.request.Request('https://api.github.com/users/YBTech7/repos?per_page=100&type=owner',headers=headers),timeout=30) as response:
 repos=[r for r in json.load(response) if not r.get('private',False)]
count=len(repos);stars=sum(r.get('stargazers_count',0) for r in repos)
langs=sorted({r['language'] for r in repos if r.get('language')})
updated=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
metrics=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 160"><rect width="900" height="160" rx="16" fill="#261912"/><text x="26" y="40" fill="#D9BE9D" font-family="monospace" font-size="20">Y &amp; B · PUBLIC ENGINEERING METRICS</text><text x="26" y="93" fill="#FFF9F4" font-family="sans-serif" font-size="30">{count} public repositories · {stars} stars</text><text x="26" y="122" fill="#E5D6CA" font-size="16">Languages: {html.escape(", ".join(langs) or "Not reported")}</text><text x="26" y="146" fill="#D9BE9D" font-size="12">Updated {updated}; public API snapshot (up to 100 repositories)</text></svg>'
(out/'metrics.svg').write_text(metrics)
city=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 280"><rect width="900" height="280" rx="16" fill="#261912"/><text x="24" y="40" fill="#D9BE9D" font-size="24">PUBLIC REPOSITORY CITY</text><text x="24" y="62" fill="#E5D6CA" font-size="13">One tile per public repository; tile height is decorative, not contributions.</text>']
for i,r in enumerate(repos[:12]):
 x=32+(i%6)*144;y=116+(i//6)*96
 city.append(f'<path d="M{x} {y} l45 -19 45 19 -45 20 Z" fill="#D9BE9D" stroke="#FFF9F4"/><path d="M{x} {y} v28 l45 20 v-28 Z" fill="#916E55"/><path d="M{x+45} {y+20} v28 l45 -20 v-28 Z" fill="#74553F"/><text x="{x+45}" y="{y+67}" font-size="11" text-anchor="middle" fill="#FFF9F4">{html.escape(r["name"][:18])}</text>')
city.append('</svg>');(out/'city.svg').write_text(''.join(city))
pac='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 145"><rect width="900" height="145" rx="14" fill="#261912"/><text x="24" y="30" font-size="21" fill="#D9BE9D">ENGINEERING PLAYFIELD</text><text x="24" y="51" font-size="12" fill="#E5D6CA">Decorative animation — not a measurement</text><g fill="#D9BE9D">'+''.join(f'<circle cx="{i*54+75}" cy="92" r="4"/>' for i in range(14))+'</g><path d="M0 0 L30 -18 A37 37 0 1 0 30 18 Z" fill="#916E55"><animateTransform attributeName="transform" type="translate" from="55 92" to="820 92" dur="11s" repeatCount="indefinite"/></path></svg>'
(out/'pacman.svg').write_text(pac)
(out/'snapshot.json').write_text(json.dumps({'updated_utc':updated,'public_repositories':count,'stars':stars,'languages':langs},indent=2))
print('Generated public repository metrics:',count)
