"""Checagem do Boquinhas ABC antes de enviar.
Uso:  python3 testes/checar.py           (gera o app e testa no Chromium)
      python3 testes/checar.py --rapido  (só build e arquivos, sem navegador)
Precisa de Python 3 e, para o teste no navegador, do Playwright (pip install playwright && playwright install chromium).
Erro → código de saída 1. Não envie com erro."""
import functools, http.server, json, os, re, subprocess, sys, threading

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ERROS, OKS = [], []
def ok(msg): OKS.append(msg); print("  ok   " + msg)
def erro(msg): ERROS.append(msg); print("  ERRO " + msg)
def checa(cond, msg): ok(msg) if cond else erro(msg)

# ---------------------------------------------------------------- build e arquivos
print("Build e arquivos")
VERSION = open(os.path.join(ROOT, "VERSION")).read().strip()
out = subprocess.run([sys.executable, os.path.join(ROOT, "src", "build.py")], capture_output=True, text=True)
checa(out.returncode == 0 and out.stdout.startswith("ok v" + VERSION), f"build imprime ok v{VERSION}")

top = re.search(r"^## (\S+) \((\d{4}-\d\d-\d\d)\)", open(os.path.join(ROOT, "CHANGELOG.md"), encoding="utf-8").read(), re.M)
checa(top and top.group(1) == VERSION, "CHANGELOG começa pela versão do VERSION")

html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
checa("%%" not in html, "nenhum marcador %% sobrando no index.html")
checa(open(os.path.join(ROOT, "404.html"), encoding="utf-8").read() == html, "404.html igual ao index.html")

sw = open(os.path.join(ROOT, "sw.js"), encoding="utf-8").read()
checa(f'"boquinhas-v{VERSION}"' in sw, "cache do service worker com a versão atual")
files = json.loads(re.search(r"const FILES = (\[.*?\]);", sw).group(1))
man = json.load(open(os.path.join(ROOT, "manifest.webmanifest"), encoding="utf-8"))
refs = [f for f in files if f != "./"] + [i["src"] for i in man["icons"]]
refs += re.findall(r'(?:href|src)="((?:assets/)[^"]+)"', html)
faltando = [f for f in refs if not os.path.isfile(os.path.join(ROOT, f))]
checa(not faltando, "todo arquivo citado no app, manifest e service worker existe" + (f": falta {faltando}" if faltando else ""))

tpl = open(os.path.join(ROOT, "src", "template.html"), encoding="utf-8").read()
colo = [t for t in ["vira som de", "fica igual ao", "não dá para", "Não achei", "Não consegui", "dentro do Claude"] if t in tpl]
checa(not colo, "textos sem as expressões coloquiais já trocadas" + (f": {colo}" if colo else ""))

checa('ks.filter(k => k.startsWith("boquinhas-")' in sw, "service worker só apaga os próprios caches (não apaga o offline do MedPrumo)")

css = re.search(r"<style>(.*?)</style>", tpl, re.S).group(1)
checa(":focus-visible{outline" in css, "contorno de foco no teclado (:focus-visible)")
semfoco = [r for r in re.findall(r"([^{}]+)\{[^{}]*outline:\s*(?:none|0)", css) if r.strip() != "#dcard:focus"]
checa(not semfoco, "nenhum outline:none além da ficha (#dcard)" + (f": {semfoco}" if semfoco else ""))

# contraste: regras com cor de texto e fundo juntas, mínimo 4,5:1 (WCAG AA)
VARS = dict(re.findall(r"--([\w-]+):(#[0-9a-fA-F]{3,6})", css))
def rgb(v):
    v = VARS.get(v[6:-1], "") if v.startswith("var(--") else v
    if not re.fullmatch(r"#[0-9a-fA-F]{3}|#[0-9a-fA-F]{6}", v): return None
    v = v[1:] if len(v) == 7 else "".join(c * 2 for c in v[1:])
    return [int(v[i:i + 2], 16) / 255 for i in (0, 2, 4)]
def lum(c): return sum(k * (x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4) for k, x in zip((.2126, .7152, .0722), c))
baixo = []
for sel, corpo in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
    c, f = re.search(r"(?:^|;)color:([^;]+)", corpo), re.search(r"background(?:-color)?:([^;]+)", corpo)
    a, b = c and rgb(c.group(1).strip()), f and rgb(f.group(1).strip())
    if a and b:
        r = (max(lum(a), lum(b)) + .05) / (min(lum(a), lum(b)) + .05)
        if r < 4.5: baixo.append(f"{sel.strip()} {r:.1f}:1")
checa(not baixo, "contraste de texto e fundo de pelo menos 4,5:1" + (f": {baixo}" if baixo else ""))

for lic in ["Andika", "Nunito", "Baloo2", "PlaywriteBR"]:
    checa(os.path.isfile(os.path.join(ROOT, "src", "fonts", f"LICENSE-{lic}.txt")), f"licença da fonte {lic} em src/fonts/")

# ---------------------------------------------------------------- navegador
if "--rapido" in sys.argv:
    print(f"\n{len(OKS)} ok, {len(ERROS)} erro(s) (sem navegador)"); sys.exit(1 if ERROS else 0)

print("Navegador (Chromium)")
from playwright.sync_api import sync_playwright

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{srv.server_port}/index.html"

with sync_playwright() as p:
    b = p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])

    # 1) celular em pé: fichas, botões e jogo
    pg = b.new_page(viewport={"width": 390, "height": 844}, has_touch=True)
    falhas = []
    pg.on("pageerror", lambda e: falhas.append(str(e)))
    pg.on("console", lambda m: m.type == "error" and falhas.append(m.text))
    pg.goto(URL); pg.wait_for_timeout(600)
    n = pg.locator(".tile").count()
    checa(n == 34, f"34 fichas na tela inicial (achou {n})")
    abriu = 0
    for i in range(n):
        pg.locator(".tile").nth(i).click()
        if pg.evaluate("document.body.classList.contains('show-detail')"): abriu += 1
        for bt in ["#bSom", "#bOno", "#bNome", "#bSil"]:
            if pg.locator(bt).is_visible(): pg.locator(bt).click()
        pg.keyboard.press("Escape"); pg.wait_for_timeout(30)
    checa(abriu == n, f"todas as fichas abrem ({abriu}/{n}) e os botões Som, Barulhinho, Nome e Sílabas rodam")
    checa(not pg.evaluate("document.body.classList.contains('show-detail')"), "Escape fecha a ficha")

    # som automático não toca ficha antiga nem fora da ficha
    pg.evaluate("""()=>{window.__LOG=[];const o=window.playSound;window.playSound=(M,c,d)=>{__LOG.push(c.id+(document.body.classList.contains('show-detail')?'':'!'));return o(M,c,d)};}""")
    pg.locator(".tile").first.click(); pg.wait_for_timeout(80); pg.click("#next"); pg.wait_for_timeout(80); pg.click("#next")
    pg.wait_for_timeout(80); pg.click("#back"); pg.wait_for_timeout(900)
    log = pg.evaluate("__LOG")
    checa(not log, "passar fichas rápido e voltar não toca som de ficha antiga" + (f": {log}" if log else ""))
    # trocar de ficha corta o som anterior
    pg.locator(".tile").first.click(); pg.wait_for_timeout(800); pg.click("#next"); pg.wait_for_timeout(750)
    n_sons = pg.evaluate("PLAYING.size")
    checa(n_sons <= 1, f"trocar de ficha não deixa sons um por cima do outro (tocando: {n_sons})")
    pg.keyboard.press("Escape"); pg.wait_for_timeout(100)

    pg.click('nav.tabs button[data-v="jogo"]'); pg.wait_for_timeout(500)
    checa(pg.locator("#gopts .opt").count() == 3, "jogo mostra 3 opções")
    r = pg.evaluate("""()=>{const m=gamePool(),N=m.size,seq=[],bad=[];
      for(let k=0;k<N*3;k++){const R=pickRound();seq.push(R.ans.up);
        const syn=R.opts.map(o=>o.syn).filter(Boolean); if(new Set(syn).size<syn.length) bad.push(R.opts.map(o=>o.up).join(''));
        if(new Set(R.opts.map(o=>o.up)).size<3) bad.push('dup');}
      let rep=0;for(let s=0;s+N<=seq.length;s+=N) if(new Set(seq.slice(s,s+N)).size<N) rep++;
      return {N,bad,rep,inicio:seq.length};}""")
    checa(not r["bad"], "jogo não mistura letras com o mesmo som" + (f": {r['bad'][:5]}" if r["bad"] else ""))
    pg.evaluate("localStorage.clear()")
    r2 = pg.evaluate("""()=>{DECK=[];RECENT=[];LASTOPT=[];const N=gamePool().size,seq=[];
      for(let k=0;k<N*3;k++) seq.push(pickRound().ans.up);
      let rep=0;for(let s=0;s<seq.length;s+=N) if(new Set(seq.slice(s,s+N)).size<N) rep++;return rep;}""")
    checa(r2 == 0, "jogo não repete letra antes de passar todas")
    pg.click("#gopts .opt >> nth=0"); pg.wait_for_timeout(200)
    sw_ok = pg.evaluate("""navigator.serviceWorker.register('sw.js').then(r=>new Promise(res=>{
      const w=r.installing||r.waiting||r.active; if(w.state==='activated')return res(true);
      w.addEventListener('statechange',()=>{if(w.state==='activated')res(true);if(w.state==='redundant')res(false);});
      setTimeout(()=>res(false),8000);})).catch(()=>false)""")
    checa(sw_ok, "service worker instala e guarda todos os arquivos (uso offline)")
    checa(not falhas, "sem erro no console" + (f": {falhas[:3]}" if falhas else ""))
    pg.close()

    # 2) iPhone SE deitado: botão Som visível sem rolar
    pg = b.new_page(viewport={"width": 667, "height": 375}, has_touch=True, is_mobile=True)
    pg.goto(URL); pg.wait_for_timeout(400); pg.locator(".tile").first.click(); pg.wait_for_timeout(300)
    bb = pg.locator("#bSom").bounding_box()
    checa(bb and bb["y"] + bb["height"] <= 375 and pg.evaluate("scrollY") == 0, "iPhone SE deitado: botão Som visível sem rolar")
    pg.close()

    # 3) reduzir movimento
    ctx = b.new_context(reduced_motion="reduce", viewport={"width": 390, "height": 844})
    pg = ctx.new_page(); pg.goto(URL); pg.wait_for_timeout(300)
    pg.click('#ordSeg button[data-o="vc"]')
    anim = pg.evaluate("getComputedStyle(document.querySelector('.grid.in .tile')).animationName")
    checa(anim == "none", "reduzir movimento: fichas sem animação")
    ctx.close(); b.close()
srv.shutdown()

print(f"\n{len(OKS)} ok, {len(ERROS)} erro(s)")
sys.exit(1 if ERROS else 0)
