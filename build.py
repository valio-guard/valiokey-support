"""Render index.md, support.md and privacy.md to the matching .html pages (same style as before).
Run: uv run --with markdown python3 build.py"""
import html, re, markdown
STYLE = ("body{font:18px/1.65 system-ui,sans-serif;color:#1d2b3a;background:#f9fbfd;margin:0}main{max-width:44rem;margin:0 auto;padding:3rem 1.25rem 5rem}"
         "nav{margin-bottom:2rem;font-size:1rem}a{color:#2456b8;text-underline-offset:.18em}h1{font-size:2.2rem;line-height:1.2;letter-spacing:-.03em}"
         "h2{font-size:1.35rem;line-height:1.3;margin-top:2rem}h3{font-size:1.1rem;margin-top:1.5rem}p{margin:1rem 0}ul,ol{padding-left:1.25rem}li{margin:.4rem 0}.t{overflow-x:auto}"
         "table{border-collapse:collapse;width:100%;font-size:1rem}th,td{border-bottom:1px solid #d5dde8;padding:.55rem .5rem;text-align:left;vertical-align:top}"
         "footer{margin-top:3rem;border-top:1px solid #d5dde8;padding-top:1rem;font-size:.9rem;color:#4a5a6e}a:focus-visible{outline:3px solid #2456b8;outline-offset:4px}")
NAV = '<nav aria-label="Support navigation"><a href="index.html">ValioKey</a> · <a href="support.html">Support</a> · <a href="privacy.html">Privacy</a></nav>'
FOOT = '<footer>ValioKey · Contact <a href="mailto:support@valioguard.com">support@valioguard.com</a></footer>'
for name, title in [("index", "ValioKey"), ("support", "ValioKey — Support"), ("privacy", "ValioKey — Privacy")]:
    src = open(f"{name}.md", encoding="utf-8").read()
    body = markdown.markdown(src, extensions=["tables", "toc"], output_format="html")
    body = body.replace("<table>", '<div class="t"><table>').replace("</table>", "</table></div>")
    body = body.replace("<th>", '<th scope="col">')
    body = re.sub(r'href="([a-z]+)\.md', r'href="\1.html', body)
    page = (f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>{html.escape(title)}</title><style>{STYLE}</style></head><body><main>{NAV}{body}{FOOT}</main></body></html>\n")
    open(f"{name}.html", "w", encoding="utf-8").write(page)
    print("wrote", name + ".html")
