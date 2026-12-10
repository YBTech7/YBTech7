from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1]
dest=root/"_site"
if dest.exists(): shutil.rmtree(dest)
shutil.copytree(root/"site",dest)
(dest/"assets").mkdir(exist_ok=True)
for f in (root/"assets").glob("*.svg"): shutil.copy2(f,dest/"assets"/f.name)
for f in dest.glob("*.html"): f.write_text(f.read_text().replace("../assets/","assets/"))
(dest/".nojekyll").touch()
print("Published site files:",len(list(dest.rglob("*"))))
