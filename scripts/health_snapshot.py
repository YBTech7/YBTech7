import datetime,json,urllib.request,urllib.error
from pathlib import Path
out=Path("health");out.mkdir(exist_ok=True)
checks=[]
for name,url in [("GitHub profile","https://github.com/YBTech7"),("Pages home","https://ybtech7.github.io/YBTech7/"),("Portfolio","https://ybtech7.github.io/YBTech7/showcase.html"),("Lab","https://ybtech7.github.io/YBTech7/lab.html")]:
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"YBTech7-health"}),timeout=20) as resp: status=resp.status
  error=None
 except urllib.error.HTTPError as e:status=e.code;error=str(e)
 except Exception as e:status=None;error=str(e)
 checks.append({"name":name,"url":url,"status":status,"ok":status is not None and 200<=status<400,"error":error})
data={"checked_at_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"checks":checks}
(out/"snapshot.json").write_text(json.dumps(data,indent=2))
lines=["# Website availability snapshot","",data["checked_at_utc"],"","This is an individual observation, not continuous uptime proof.","","| Endpoint | HTTP | Result |","|---|---|---|"]
for c in checks:lines.append("| ["+c["name"]+"]("+c["url"]+") | "+str(c["status"])+" | "+("PASS" if c["ok"] else "FAIL")+" |")
(out/"report.md").write_text("\n".join(lines)+"\n")
print("\n".join(lines))
if not all(c["ok"] for c in checks):raise SystemExit("Availability checks failed; see uploaded evidence")
