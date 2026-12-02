"""Render the ComfortWear nurse Reddit-style lander from copy.json (StefanBrain's copy) and photos.json.

Usage: python3 build.py            -> writes index.html next to this file
Every word on the page comes from copy.json; this script only lays it out.
"""
import html
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
COPY = json.loads((HERE / "copy.json").read_text())
PHOTOS = json.loads((HERE / "photos.json").read_text()) if (HERE / "photos.json").exists() else {}
# Photos are matched in order of appearance: post photos, then comment/reply photos.
POST_PHOTOS = ["closet", "pov_shift"]
COMMENT_PHOTOS = ["breakroom", "frontdoor"]
_comment_photo_i = [0]


def uname(n):
    return n[2:] if n.startswith("u/") else n
PRODUCT_URL = "https://comfortorthowear.com/products/non-slip-ortho-stretch-cushion-shoes?utm_source=advertorial&utm_medium=lander&utm_campaign=nurse_reddit"
PRODUCT_IMG = "images/pdp/pdp_01.jpg"
AVATAR_COLORS = ["#46d160", "#0079d3", "#ff585b", "#ffb000", "#7193ff", "#ff66ac", "#0dd3bb", "#a06a42", "#8b5cf6", "#24a0ed"]


def md(text):
    """Escape, then allow **bold**, *italic* and line breaks from StefanBrain's markdown."""
    t = html.escape(text.strip())
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    paras = [p for p in re.split(r"\n\s*\n", t) if p.strip()]
    return "".join(f"<p>{p.replace(chr(10), '<br>')}</p>" for p in paras)


def color_for(name):
    return AVATAR_COLORS[sum(map(ord, name)) % len(AVATAR_COLORS)]


def avatar(name, size=28):
    return (f'<span class="av" style="background:{color_for(name)};width:{size}px;height:{size}px">'
            '<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="7.2" r="3.4" fill="#fff"/>'
            '<path d="M3.6 17c.8-3.4 3.4-5.2 6.4-5.2s5.6 1.8 6.4 5.2" fill="#fff"/></svg></span>')


UP = ('<svg class="up" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 2.5 2.8 10.2h4.4V17h5.6v-6.8h4.4z"/></svg>')
DOWN = ('<svg class="down" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 17.5l7.2-7.7h-4.4V3H7.2v6.8H2.8z" '
        'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>')
BUBBLE = ('<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 3c4.4 0 8 2.9 8 6.6s-3.6 6.6-8 6.6c-1 0-2-.1-2.9-.4L3 17'
          'l1-3.4C2.8 12.5 2 11.1 2 9.6 2 5.9 5.6 3 10 3z" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>')
CHECK = ('<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="9" fill="#46a35e"/>'
         '<path d="m6 10.3 2.6 2.6L14.2 7" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>')
ARROW = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h11m-4.5-4.5L15 10l-4.5 4.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
COMMUNITY_ICON = ('<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M7 25.5c0-2 1.2-3.3 3-3.6l6.3-1.1c1.2-.2 2.2-1 2.7-2.1'
                  'l1.4-3.1c.4-.9 1.6-1.1 2.3-.4l1.9 1.9c.7.7 1.6 1.1 2.6 1.1h2.6c2.5 0 4.5 2 4.5 4.5v3.2c0 .9-.7 1.6-1.6 1.6'
                  'H8.6c-.9 0-1.6-.7-1.6-1.6z" fill="#fff"/><path d="M7.5 29.5h26" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>'
                  '<path d="M9 13.5h3.2l1.6-3.4 2.4 6.6 1.6-3.2H21" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def photo(key, cls="ph", label=None):
    p = PHOTOS.get(key)
    if not p:
        return ""
    label = label if label is not None else p.get("label")
    label = f'<span class="tag">{html.escape(label)}</span>' if label else ""
    return (f'<figure class="{cls}">{label}<img src="{p["src"]}" alt="{html.escape(p.get("alt", ""))}" '
            f'loading="lazy" width="{p.get("w", 800)}" height="{p.get("h", 1000)}"></figure>')


def op_badge(is_op):
    return '<span class="op">OP</span>' if is_op else ""


def link_card(card):
    if not card or not card.get("title"):
        return ""
    return (f'<a class="lcard" href="{PRODUCT_URL}"><img src="{PRODUCT_IMG}" alt="" width="96" height="96">'
            f'<span><small>{html.escape(card["domain"])}</small><b>{html.escape(card["title"])}</b>'
            f'<em>{html.escape(card["price_line"])}</em></span></a>')


def comment(c, key, depth=0):
    pinned = '<span class="pin">&#128204; Pinned</span>' if c.get("pinned") else ""
    ph = ""
    if c.get("photo_brief") and _comment_photo_i[0] < len(COMMENT_PHOTOS):
        ph = photo(COMMENT_PHOTOS[_comment_photo_i[0]])
        _comment_photo_i[0] += 1
    reps = "".join(comment(r, f"{key}_r{j + 1}", depth + 1) for j, r in enumerate(c.get("replies", [])))
    return f'''<div class="cm{' reply' if depth else ''}">
  <div class="ch">{avatar(c["username"], 26)}<b>{html.escape(uname(c["username"]))}</b>{op_badge(c.get("is_op"))}<span class="age">&middot; {html.escape(c["age"])}</span>{pinned}</div>
  <div class="cb">{md(c["text"])}{ph}{link_card(c.get("link_card"))}
    <div class="ca"><span class="vote">{UP}<b>{html.escape(c["upvotes"])}</b>{DOWN}</span><span class="act">{BUBBLE}Reply</span></div>
    {f'<div class="replies">{reps}</div>' if reps else ''}
  </div>
</div>'''


def post_blocks(blocks):
    out, pics = [], []
    n_photos = sum(1 for b in blocks if b["type"] == "photo")

    def flush():
        if pics:
            out.append(f'<div class="pics n{len(pics)}">{"".join(pics)}</div>')
            pics.clear()

    k = 0
    for b in blocks:
        if b["type"] == "photo":
            k += 1
            fig = photo(POST_PHOTOS[k - 1]) if k <= len(POST_PHOTOS) else ""
            cap = f'<figcaption>{html.escape(b["text"])}</figcaption>' if b.get("text") else ""
            pics.append(fig.replace("</figure>", cap + "</figure>") if fig else "")
            continue
        flush()
        if b["type"] == "paragraph":
            out.append(md(b["text"]))
        elif b["type"] == "list_heading":
            out.append(f'<p class="lh"><strong>{html.escape(b["text"].strip("*"))}</strong></p>')
        elif b["type"] == "list":
            items = "".join(f"<li>{md(i)[3:-4]}</li>" for i in b["items"])
            out.append(f"<ul>{items}</ul>")
    flush()
    return "\n".join(out)


def bullets(items):
    return "".join(f"<li>{CHECK}<span>{html.escape(i)}</span></li>" for i in items)


def price_html(line):
    """Price line from StefanBrain, with any $ amounts styled: first = price, second = struck compare-at."""
    esc = html.escape(line)
    amounts = re.findall(r"\$\d[\d,]*(?:\.\d\d)?", esc)
    if len(amounts) >= 2:
        esc = esc.replace(amounts[0], f'<b class="now">{amounts[0]}</b>', 1)
        esc = esc.replace(amounts[1], f'<s>{amounts[1]}</s>', 1)
    elif amounts:
        esc = esc.replace(amounts[0], f'<b class="now">{amounts[0]}</b>', 1)
    return f'<p class="price">{esc}</p>'


def build():
    c = COPY
    s, p, pc, sb = c["subreddit"], c["post"], c["promoted_card"], c["sticky_bar"]
    comments = "\n".join(comment(cm, f"c{i + 1}") for i, cm in enumerate(c["comments"]))
    promo = f'''<section class="card promo" id="offer">
  <div class="ph-head"><span class="brand">CW</span><b>ComfortWear</b><span class="age">&middot; {html.escape(pc["label"])}</span></div>
  <h2>{html.escape(pc["headline"])}</h2>
  <a href="{PRODUCT_URL}" class="promo-img"><img src="{"images/pdp/pdp_08.jpg"}" alt="ComfortWear Ortho Stretch Cushion Shoe" width="800" height="800" loading="lazy"></a>
  <ul class="checks">{bullets(pc["bullets"])}</ul>
  {price_html(pc["price_line"])}
  <a class="btn" href="{PRODUCT_URL}">{html.escape(pc["cta"])} {ARROW}</a>
</section>'''
    side_feature = f'''<section class="card feat">
  <h3>{html.escape(pc["label"])}</h3>
  <a href="{PRODUCT_URL}"><img src="{PRODUCT_IMG}" alt="ComfortWear Ortho Stretch Cushion Shoe" width="800" height="800"></a>
  <ul class="checks">{bullets(pc["bullets"])}</ul>
  {price_html(pc["price_line"])}
  <a class="btn" href="{PRODUCT_URL}">{html.escape(pc["cta"])} {ARROW}</a>
</section>'''
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(c["page_title"])}</title>
<meta name="description" content="{html.escape(c["meta_description"])}">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
<style>
:root{{--bg:#dae0e6;--card:#fff;--ink:#1c1c1c;--meta:#787c7e;--line:#edeff1;--blue:#0079d3;--orange:#ff4500;--green:#46d160}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.6 "IBM Plex Sans",-apple-system,Segoe UI,Roboto,Arial,sans-serif;-webkit-font-smoothing:antialiased}}
a{{color:var(--blue)}}
img{{max-width:100%;height:auto;display:block}}
.banner{{height:64px;background:linear-gradient(100deg,#0a5dc2,#2e9bff 60%,#7cc7ff)}}
.chead{{background:#fff}}
.chead .in{{max-width:1080px;margin:0 auto;padding:0 16px 12px;display:flex;align-items:flex-end;gap:12px}}
.cicon{{width:72px;height:72px;border-radius:50%;background:var(--orange);border:4px solid #fff;margin-top:-26px;display:grid;place-items:center;flex:none}}
.cicon svg{{width:44px;height:44px}}
.cname h1{{font-size:22px;line-height:1.2;margin:0}}
.cname span{{color:var(--meta);font-size:13px}}
.join{{margin-left:auto;border:1px solid var(--blue);color:var(--blue);background:#fff;border-radius:999px;padding:5px 22px;font:600 14px "IBM Plex Sans",sans-serif;cursor:pointer}}
.join.on{{background:var(--blue);color:#fff}}
.wrap{{max-width:1080px;margin:0 auto;padding:16px 16px 40px;display:grid;grid-template-columns:minmax(0,1fr) 312px;gap:24px;align-items:start}}
.card{{background:var(--card);border:1px solid #ccc;border-radius:6px}}
.post{{padding:12px 16px 4px}}
.meta{{display:flex;flex-wrap:wrap;align-items:center;gap:6px;font-size:12px;color:var(--meta)}}
.meta b{{color:var(--ink)}}
.spons{{background:#edeff1;color:#555;font-weight:600;border-radius:3px;padding:0 6px;font-size:11px}}
.av{{border-radius:50%;display:inline-grid;place-items:center;flex:none}}
.av svg{{width:70%;height:70%}}
.post h2.title{{font-size:21px;line-height:1.3;margin:8px 0 6px;font-weight:600}}
.flair{{display:inline-block;background:var(--green);color:#fff;font-size:12px;font-weight:600;border-radius:999px;padding:1px 9px;margin-bottom:6px}}
.body p{{margin:0 0 12px}}
.body ul{{margin:0 0 14px;padding-left:22px}}
.body li{{margin-bottom:6px}}
.pics{{display:grid;gap:8px;margin:4px 0 14px}}
.pics.n2{{grid-template-columns:1fr 1fr}}
figure{{margin:0;position:relative}}
.ph img{{border-radius:8px;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;background:#f2f2f2}}
.pics.n1 .ph{{max-width:440px}}
figcaption{{font-size:12px;color:var(--meta);margin-top:4px}}
.tag{{position:absolute;top:8px;left:8px;background:rgba(0,0,0,.65);color:#fff;font-size:12px;font-weight:600;padding:2px 8px;border-radius:4px}}
.edit{{display:block;color:inherit;text-decoration:none;background:#fff8e1;border-radius:6px;padding:10px 12px;margin:0 0 12px;font-size:15px}}
.edit p{{margin:0}}
.bar{{display:flex;gap:6px;align-items:center;padding:6px 0 8px;color:var(--meta);font-weight:600;font-size:13px}}
.vote,.act{{display:inline-flex;align-items:center;gap:4px;background:#f6f7f8;border-radius:999px;padding:4px 10px}}
.vote svg,.act svg{{width:18px;height:18px}}
.up{{fill:var(--orange)}}
.down{{color:var(--meta)}}
.vote b{{color:var(--ink)}}
.thread{{margin-top:12px;padding:12px 16px 16px}}
.sort{{font-size:13px;color:var(--meta);padding-bottom:10px;border-bottom:1px solid var(--line);margin-bottom:12px}}
.sort b{{color:var(--blue)}}
.cm{{margin-top:14px}}
.ch{{display:flex;align-items:center;gap:6px;font-size:13px;flex-wrap:wrap}}
.ch b{{font-weight:600}}
.age{{color:var(--meta);font-size:12px}}
.op{{background:var(--blue);color:#fff;font-size:10px;font-weight:700;border-radius:3px;padding:0 5px}}
.pin{{color:#2a9d4b;font-size:12px;font-weight:600}}
.cb{{margin-left:13px;padding-left:19px;border-left:2px solid var(--line)}}
.cb p{{margin:4px 0 8px}}
.cb .ph img{{max-width:330px;aspect-ratio:4/5}}
.ca{{display:flex;gap:8px;align-items:center;font-size:12px;color:var(--meta);font-weight:600}}
.ca .vote,.ca .act{{background:none;padding:2px 0}}
.ca .vote svg,.ca .act svg{{width:16px;height:16px}}
.replies{{margin-top:2px}}
.lcard{{display:flex;gap:12px;align-items:center;border:1px solid #d7dadc;border-radius:10px;padding:8px;margin:6px 0 10px;text-decoration:none;color:var(--ink);max-width:440px}}
.lcard img{{width:84px;height:84px;object-fit:cover;border-radius:6px;background:#f4f4f4}}
.lcard span{{display:flex;flex-direction:column;gap:2px;line-height:1.3}}
.lcard small{{color:var(--meta)}}
.lcard em{{font-style:normal;font-weight:700}}
.ilink{{display:flex;justify-content:space-between;align-items:center;gap:10px;border:1.5px solid var(--blue);border-radius:999px;padding:10px 18px;margin-top:22px;font-weight:600;text-decoration:none}}
.ilink svg{{width:18px;height:18px;flex:none}}
.promo{{margin-top:12px;padding:16px}}
.ph-head{{display:flex;gap:6px;align-items:center;font-size:13px}}
.brand{{width:26px;height:26px;border-radius:50%;background:#7a2fe0;color:#fff;font-size:10px;font-weight:700;display:grid;place-items:center}}
.promo h2{{font-size:20px;line-height:1.3;margin:10px 0 12px}}
.promo-img img{{border-radius:8px;width:100%;aspect-ratio:1/1;object-fit:cover;background:#f6f6f6}}
.checks{{list-style:none;padding:0;margin:14px 0}}
.checks li{{display:flex;gap:8px;align-items:flex-start;margin-bottom:8px;line-height:1.45}}
.checks svg{{width:18px;height:18px;flex:none;margin-top:2px}}
.price{{margin:6px 0 12px;font-size:15px}}
.price .now{{font-size:26px;margin-right:4px}}
.price s{{color:var(--meta)}}
.btn{{display:flex;justify-content:center;align-items:center;gap:8px;background:var(--orange);color:#fff;text-decoration:none;font-weight:700;font-size:17px;border-radius:999px;padding:13px 18px;text-align:center;line-height:1.25}}
.btn svg{{width:18px;height:18px;flex:none}}
.btn:hover{{background:#e03d00}}
aside{{display:grid;gap:16px;align-self:stretch;align-content:start}}
aside .feat{{position:sticky;top:16px}}
.about h3{{margin:0;background:var(--blue);color:#fff;font-size:14px;padding:10px 14px;border-radius:5px 5px 0 0}}
.about .in{{padding:12px 14px;font-size:14px}}
.stats{{display:flex;gap:28px;margin:10px 0;padding-bottom:10px;border-bottom:1px solid var(--line)}}
.stats b{{display:block;font-size:16px}}
.stats span{{font-size:12px;color:var(--meta)}}
.about small{{color:var(--meta)}}
.feat{{padding:14px}}
.feat h3{{margin:0 0 10px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--meta)}}
.feat img{{border-radius:6px;aspect-ratio:1/1;object-fit:contain;width:100%;max-height:230px;background:#fafafa}}
.feat .btn{{font-size:15px}}
footer{{text-align:center;font-size:12px;color:#5f6368;padding:0 16px 110px;max-width:720px;margin:0 auto}}
.sticky{{position:fixed;left:12px;right:12px;bottom:12px;display:none;align-items:center;gap:10px;background:var(--orange);color:#fff;text-decoration:none;border-radius:999px;padding:6px 16px 6px 6px;box-shadow:0 6px 20px rgba(0,0,0,.25);transform:translateY(140%);transition:transform .25s;z-index:5}}
.sticky.show{{transform:none}}
.sticky img{{width:46px;height:46px;border-radius:50%;background:#fff;object-fit:cover}}
.sticky span{{font-weight:700;font-size:15px;line-height:1.2;flex:1}}
.sticky b{{white-space:nowrap}}
.mobile-only{{display:none}}
@media (max-width:960px){{
  .wrap{{grid-template-columns:1fr;padding:10px 8px 30px}}
  aside{{display:none}}
  .mobile-only{{display:block}}
  .sticky{{display:flex}}
  .post h2.title{{font-size:19px}}
  .chead .in{{padding:0 12px 10px}}
  .cicon{{width:60px;height:60px}}
  .cname h1{{font-size:18px}}
  .cb{{margin-left:12px;padding-left:12px}}
  .reply .cb{{padding-left:10px}}
  .cb .ph img{{max-width:100%}}
}}
@media (min-width:961px){{ footer{{padding-bottom:40px}} }}
</style>
</head>
<body>
<div class="banner"></div>
<header class="chead"><div class="in">
  <div class="cicon">{COMMUNITY_ICON}</div>
  <div class="cname"><h1>{html.escape(s["name"])}</h1><span>{html.escape(s["handle"])}</span></div>
  <button class="join" type="button" onclick="this.classList.toggle('on');this.textContent=this.classList.contains('on')?'Joined':'Join'">Join</button>
</div></header>
<div class="wrap">
<main>
  <article class="card post">
    <div class="meta">{avatar(s["handle"], 20)}<b>{html.escape(s["handle"])}</b><span>&middot; Posted by u/{html.escape(uname(p["username"]))} &middot; {html.escape(p["age"])}</span><span class="spons">Sponsored</span></div>
    <h2 class="title">{html.escape(p["title"])}</h2>
    <span class="flair">{html.escape(p["flair"])}</span>
    <div class="body">{post_blocks(p["blocks"])}
      <a class="edit" href="#comments">{md(p["edit"])}</a>
    </div>
    <div class="bar"><span class="vote">{UP}<b>{html.escape(p["upvotes"])}</b>{DOWN}</span><span class="act">{BUBBLE}{html.escape(p["comment_count"])} Comments</span></div>
  </article>
  <section class="card thread" id="comments">
    <div class="sort">Sort by: <b>Top &#9662;</b></div>
    {comments}
    <a class="ilink" href="{PRODUCT_URL}">{html.escape(c["inline_cta"])} {ARROW}</a>
  </section>
  <div class="mobile-only">{promo}</div>
</main>
<aside>
  <section class="card about"><h3>About Community</h3><div class="in">
    <p style="margin:0">{html.escape(s["description"])}</p>
    <div class="stats"><div><b>{html.escape(re.sub(r"\s*members$", "", s["members"], flags=re.I))}</b><span>Members</span></div><div><b>{html.escape(re.sub(r"\s*online$", "", s["online"], flags=re.I))}</b><span>Online</span></div></div>
    <small>{html.escape(s["created"])}</small></div></section>
  {side_feature}
</aside>
</div>
<footer>{html.escape(c["disclosure_footer"])}</footer>
<a class="sticky" id="sticky" href="{PRODUCT_URL}"><img src="{PRODUCT_IMG}" alt=""><span>{html.escape(sb["text"])}</span><b>{html.escape(sb["cta"])}</b></a>
<script>
(function(){{var s=document.getElementById('sticky');function f(){{s.classList.toggle('show',window.scrollY>500)}}window.addEventListener('scroll',f,{{passive:true}});f();
document.querySelectorAll('.post .edit').forEach(function(a){{a.addEventListener('click',function(e){{e.preventDefault();document.getElementById('comments').scrollIntoView({{behavior:'smooth'}})}})}});}})();
</script>
</body>
</html>'''


if __name__ == "__main__":
    (HERE / "index.html").write_text(build())
    print("wrote", HERE / "index.html")
