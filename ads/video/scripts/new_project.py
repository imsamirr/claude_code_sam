"""Start a new long-form video ad project from the latest engine (COM369's edit/ is the reference implementation).
    python ads/video/scripts/new_project.py com512 [--from com369]
Creates ads/video/projects/<code>/{reference,edit,gen,build,out,tiktok,stock} and copies the project-agnostic engine:
engine4.py (render), deliver.py (master/SRT/licence sheet), text376.py (house caption system), textscan.py (burned-in text scan),
make_vo_v3.py (ElevenLabs v3 VO + alignment), qa_table.py (StefanBrain QA table), logo_sheet.py / logo_check.py (Skechers logo marking),
plus fonts. You still write: edit/vo_script.json, edit/edl<code>.py (shot list -> sources) and edit/edl4.py (adapter)."""
import shutil, sys
from pathlib import Path
code = sys.argv[1].lower(); src = sys.argv[sys.argv.index("--from") + 1] if "--from" in sys.argv else "com369"
P = Path(__file__).resolve().parents[1] / "projects"; new = P / code; old = P / src / "edit"
for d in ("reference", "edit", "gen", "build", "out", "tiktok", "stock"): (new / d).mkdir(parents=True, exist_ok=True)
for f in ("engine4.py", "deliver.py", "text376.py", "textscan.py", "make_vo_v3.py", "qa_table.py", "logo_sheet.py", "logo_check.py", "SOURCING_BRIEF.md"):
    if (old / f).exists() and not (new / "edit" / f).exists(): shutil.copy2(old / f, new / "edit" / f)
if (old / "fonts").exists() and not (new / "edit" / "fonts").exists(): shutil.copytree(old / "fonts", new / "edit" / "fonts")
(new / "edit" / "edl4.py").write_text(f'''"""engine adapter: exposes edl{code[3:]}'s shot list in the HOOKS/BODY/SECTIONS shape engine4.py expects."""
from edl{code[3:]} import build_shots, sections, MUSIC_DB, SUPER_MAX
HOOKS = {{h: [s for s in build_shots(h) if s["sec"] == h] for h in ("H1", "H2", "H3")}}
BODY = [s for s in build_shots("H1") if not s["sec"].startswith("H")]
SECTIONS = sections()
''') if not (new / "edit" / "edl4.py").exists() else None
print("created", new, "- next: vo_script.json, make_vo_v3.py voice/TAKES, edl" + code[3:] + ".py (copy the structure of", str(P / src / "edit" / ("edl" + src[3:] + ".py")) + ")")
