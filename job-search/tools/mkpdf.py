# Resume markdown -> HTML (then pdf.js -> PDF). Usage: python3 mkpdf.py <resume.md> <out.html>
import sys, markdown
src, out = sys.argv[1], sys.argv[2]
s = open(src).read()
start = s.index("**DIOGO BARBOSA**")
mk = "### Education & Certifications" if "### Education & Certifications" in s else "### Formação e Certificações"
end = s.index("\n## ", s.index(mk))
body = s[start:end].replace("\n---\n", "\n").replace("**DIOGO BARBOSA**", "# DIOGO BARBOSA", 1)
lines = body.split("\n")
html = markdown.markdown(lines[0] + "\n\n" + "  \n".join(l for l in lines[1:5] if l.strip()) + "\n" + "\n".join(lines[5:]))
css = """body{font-family:Arial,Helvetica,sans-serif;font-size:10.5pt;line-height:1.35;color:#111;margin:0}
h1{font-size:20pt;margin:0 0 4px;letter-spacing:1px}h3{font-size:11.5pt;text-transform:uppercase;border-bottom:1.5px solid #333;padding-bottom:2px;margin:14px 0 6px}
p{margin:4px 0}ul{margin:3px 0 6px;padding-left:18px}li{margin:2px 0}"""
open(out, "w").write(f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>{html}</body></html>")
