from pathlib import Path
import re
patterns=[r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",r"gh[pousr]_[A-Za-z0-9_]{32,}",r"AIza[A-Za-z0-9_-]{35}",r"sk_live_[A-Za-z0-9]{20,}"]
bad=[]
for directory in ("site","assets","docs","scripts",".github"):
 for p in Path(directory).rglob("*"):
  if p.is_file() and p.suffix in (".js",".py",".yml",".yaml",".json",".html",".md",".svg") and p.stat().st_size<500000:
   s=p.read_text(errors="ignore")
   if any(re.search(x,s) for x in patterns):bad.append(str(p))
assert not bad,"Possible secrets: "+", ".join(bad)
print("PASS: limited common-secret-pattern scan")
