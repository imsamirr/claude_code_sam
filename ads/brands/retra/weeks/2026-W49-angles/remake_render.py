"""4K Kie scene for the Camp Snap-style remake R5 (two Retras stacked with a bow, moody backdrop).
python3 remake_render.py"""
from concurrent.futures import ThreadPoolExecutor
import render

J = {
    "r5": dict(refs=["chalk", "obsidian"], ar="4:5", style=(
        "Moody editorial product photo: soft gradient backdrop from deep slate-teal at the top to pale grey-green at"
        " the bottom, single soft key light, gentle shadow, subtle film grain."), prompt=(
        "Two Retra cameras stacked on a pale surface in the lower half of the frame: the off-white one on top, slightly"
        " rotated, the black one underneath; a big glossy sand-beige satin ribbon bow sits on the top right corner of"
        " the upper camera (not covering its wordmark or lens). Top 45% of the frame is empty gradient backdrop.")),
}
render.JOBS.update(J)
if __name__ == "__main__":
    for c in ("chalk", "obsidian"):
        render.ref_url(c)
    with ThreadPoolExecutor(2) as ex:
        list(ex.map(render.render, ["r5", "r5"][:1]))
    render.render("r5")
