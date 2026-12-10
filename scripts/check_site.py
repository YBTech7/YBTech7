from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import json
class Links(HTMLParser):
 def handle_starttag(self, tag, attrs):
  for k,v in attrs:
   if k not in ('href','src') or not v: continue
   u=urlsplit(v)
   if not u.scheme and not u.netloc and u.path:
    target=(Path('site')/u.path).resolve()
    assert target.is_file(), f'Broken local link: {v}'
for page in Path('site').glob('*.html'):Links().feed(page.read_text())
projects=json.loads(Path('site/projects.json').read_text())
assert len(projects)==4 and len({p['slug'] for p in projects})==4
for page in ['index','showcase','status','lab','insights','brochure','contact','privacy']:
 assert (Path('site')/(page+'.html')).is_file(),page
for project in projects:assert project['evidence'].startswith(project['url']+'/actions/runs/')
print('Site links and evidence structure validated')
