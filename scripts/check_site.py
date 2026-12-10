from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import json,xml.etree.ElementTree as ET
site=Path("_site").resolve()
assert site.is_dir(),"Build site first"
class Checker(HTMLParser):
 def __init__(self,page): super().__init__();self.page=page
 def handle_starttag(self,tag,attrs):
  for key,value in attrs:
   if key not in ("href","src") or not value:continue
   u=urlsplit(value)
   if u.scheme or u.netloc:continue
   if not u.path:continue
   target=(self.page.parent/u.path).resolve()
   assert target.is_relative_to(site),value
   assert target.is_file(),f"{self.page}: {value}"
for page in site.glob("*.html"):Checker(page).feed(page.read_text())
for p in [*site.rglob("*.svg"),site/"sitemap.xml"]:ET.parse(p)
projects=json.loads((site/"projects.json").read_text())
assert len(projects)==4 and len(set(p["slug"] for p in projects))==4
for p in projects:
 assert p["evidence"].startswith(p["url"]+"/actions/runs/")
for name in ("index","showcase","lab","status","insights","brochure","contact","privacy"):
 assert (site/(name+".html")).is_file(),name
print("PASS: built assets, links, SVG/XML, project evidence")
