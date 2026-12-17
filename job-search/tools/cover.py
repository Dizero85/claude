# Cover letter text -> HTML. Usage: python3 cover.py <letter.md> <out.html>
import sys, html
src, out = sys.argv[1], sys.argv[2]
paras = open(src).read().strip().split("\n\n")
head = paras[0].split("\n")
h = f"<div class='name'>{html.escape(head[0])}</div><div class='contact'>" + "<br>".join(html.escape(l) for l in head[1:]) + "</div>"
body = "".join("<p>" + "<br>".join(html.escape(l) for l in p.split("\n")) + "</p>" for p in paras[1:])
css = "body{font-family:Arial,Helvetica,sans-serif;font-size:11pt;line-height:1.45;color:#111;margin:0}.name{font-size:18pt;font-weight:bold;letter-spacing:1px}.contact{font-size:10pt;color:#333;border-bottom:1.5px solid #333;padding-bottom:8px;margin:4px 0 18px}p{margin:0 0 12px}"
open(out, "w").write(f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>{h}{body}</body></html>")
