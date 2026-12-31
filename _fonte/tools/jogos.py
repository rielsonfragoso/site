"""Refaz só a página /jogos/ (sem mexer no resto do site). Uso, na raiz do repositório: python3 _fonte/tools/jogos.py"""
import os, re, sys, datetime
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(R, "_fonte", "site"))
import build, jogos
os.makedirs(os.path.join(R, "jogos"), exist_ok=True)
open(os.path.join(R, "jogos", "index.html"), "w").write(jogos.page(build.head, build.nav, build.FOOT))
p = os.path.join(R, "sitemap.xml"); s = open(p).read(); hoje = datetime.date.today().isoformat()
u = "<url><loc>https://rielsonfragoso.com.br/jogos/</loc><lastmod>%s</lastmod></url>" % hoje
s = re.sub(r"<url><loc>https://rielsonfragoso\.com\.br/jogos/</loc>.*?</url>", "", s).replace("<url><loc>https://rielsonfragoso.com.br/trocas/", u + "<url><loc>https://rielsonfragoso.com.br/trocas/", 1)
open(p, "w").write(s); print("ok")
