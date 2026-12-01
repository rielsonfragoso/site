"""Landing page /gcm-angra/ · Simulados GCM Angra dos Reis (IDIB)."""
import html
e = html.escape
PATH = "/gcm-angra/"
YT = "https://www.youtube.com/@AcademiaMatem%C3%A1ticarj"
# links de checkout da Hotmart (preenchidos depois de criar os produtos)
CK = {
    'A': "https://pay.hotmart.com/H108745195L?off=ofit00df",      # Simulado A · R$ 11,90
    'B': "https://pay.hotmart.com/K108745222I?off=2kht0t73",      # Simulado B · R$ 11,90
    'AB': "https://pay.hotmart.com/W108745252N?off=u1fwo5zt",     # Combo A + B · R$ 17,90
    'ABE': "https://pay.hotmart.com/W108745263C?off=b9zkei0b",    # Combo A + B + e-book · R$ 21,90
}
EBOOK = "/quebrando-a-banca-idib/"

CSS = '''
.ghero{padding-block:clamp(44px,7vw,84px)}
.ghero h1{color:var(--chalk);font-size:clamp(2rem,5.2vw,3.3rem)}
.ghero h1 span{color:var(--yellow)}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips span{font:600 .85rem var(--display);border:1.5px solid currentColor;border-radius:999px;padding:5px 12px;opacity:.9}
.plans{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;align-items:stretch}
.plan{background:var(--surface);border:1.5px solid var(--line);border-radius:var(--r);padding:22px;display:flex;flex-direction:column;gap:12px;position:relative;min-width:0}
.plan img{border-radius:12px;width:100%;aspect-ratio:1;object-fit:cover}
.plan.top{border:3px solid var(--yellow);box-shadow:0 14px 34px rgba(27,42,78,.18);transform:translateY(-6px)}
.plan .flag{position:absolute;top:-14px;left:50%;transform:translateX(-50%);background:var(--yellow);color:var(--on-yellow);font:700 .8rem var(--display);padding:5px 14px;border-radius:999px;white-space:nowrap}
.plan h3{font-size:1.2rem}
.plan ul{margin:0;padding-left:18px;color:var(--muted);font-size:.95rem}
.plan .pr{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin-top:auto}
.plan .pr b{font-family:var(--display);font-size:2rem;line-height:1}
.plan .pr s{color:var(--muted)}
.plan .save{font:700 .82rem var(--display);color:var(--green)}
.plan .btn{justify-content:center}
.plan .alt{font-size:.88rem;color:var(--muted)}
.plan .alt a{color:var(--ink)}
.comp{width:100%;border-collapse:collapse;background:var(--surface);border-radius:var(--r);overflow:hidden}
.comp th,.comp td{padding:10px 12px;border-bottom:1px solid var(--line);text-align:left}
.comp th{font-family:var(--display);font-size:.8rem;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
.comp td.c,.comp th.c{text-align:center}
.two{display:grid;grid-template-columns:1fr 1fr;gap:clamp(20px,4vw,40px);align-items:start}
.two img{border:1px solid var(--line);border-radius:12px;width:100%;background:#fff}
.ticks{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:12px}
.ticks li{padding-left:30px;position:relative}
.ticks li::before{content:"✓";position:absolute;left:0;top:0;font-family:var(--display);font-weight:700;color:var(--green);font-size:1.1rem}
.faq details{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:14px 18px}
.faq summary{font-family:var(--display);font-weight:600;cursor:pointer}
.faq details p{color:var(--muted);margin-top:8px}
.soon{font:600 .9rem var(--display);color:var(--muted);border:1.5px dashed var(--line);border-radius:999px;padding:12px 18px;text-align:center}
@media (max-width:900px){.plans{grid-template-columns:1fr}.plan.top{transform:none}.two{grid-template-columns:1fr}}
'''


def buy(k, label, cls="btn"):
    if not CK[k]:
        return '<span class="soon">Disponível em breve</span>'
    return f'<a class="{cls}" href="{e(CK[k])}" target="_blank" rel="noopener">{label}</a>'


def page(head, nav, FOOT, src):
    global CK
    CK = {k: (src(v, "site_lp_gcm") if v else "") for k, v in CK.items()}
    plans = f'''
<div class="plans">
  <article class="plan">
    <img src="simA.jpg" width="600" height="600" alt="Capa do Simulado A GCM Angra dos Reis" loading="lazy">
    <h3>1 simulado</h3>
    <ul><li>60 questões no padrão do edital</li><li>Corretor online com a nota</li><li>Gabarito com a origem de cada questão</li></ul>
    <div class="pr"><b>R$ 11,90</b></div>
    {buy('A', 'Comprar o Simulado A')}
    <p class="alt">Prefere o outro? {('<a href="' + e(CK['B']) + '" target="_blank" rel="noopener">Comprar o Simulado B</a>') if CK['B'] else 'Simulado B disponível em breve'} pelo mesmo valor.</p>
  </article>
  <article class="plan">
    <img src="combo2.jpg" width="600" height="600" alt="Capa do combo Simulados A e B" loading="lazy">
    <h3>2 simulados · A + B</h3>
    <ul><li>120 questões, sem repetição</li><li>Corretor online para cada simulado</li><li>Treine, corrija e refaça com o segundo</li></ul>
    <div class="pr"><b>R$ 17,90</b><s>R$ 23,80</s></div><span class="save">Economize R$ 5,90</span>
    {buy('AB', 'Comprar os 2 simulados')}
  </article>
  <article class="plan top">
    <span class="flag">Mais completo</span>
    <img src="combo3.jpg" width="600" height="600" alt="Capa do combo Simulados A e B com o e-book Quebrando a Banca" loading="lazy">
    <h3>2 simulados + e-book</h3>
    <ul><li>Simulados A e B com corretor online</li><li>E-book <b>Quebrando a Banca #1 · IDIB</b>: 51 questões de matemática resolvidas passo a passo</li><li>Por só R$ 4,00 a mais que o combo de 2</li></ul>
    <div class="pr"><b>R$ 21,90</b><s>R$ 33,70</s></div><span class="save">Economize R$ 11,80</span>
    {buy('ABE', 'Quero o pacote completo')}
  </article>
</div>
<p class="note" style="color:var(--muted);font-size:.92rem;margin-top:14px">Separados: cada simulado custa R$ 11,90 e o <a href="{EBOOK}">e-book Quebrando a Banca #1</a> custa R$ 9,90. Pagamento pela Hotmart, com acesso imediato e garantia de 7 dias.</p>'''
    return head("Simulados GCM Angra dos Reis 2026 · Banca IDIB · com corretor online | Rielson Fragoso",
                "Dois simulados de 60 questões para a Guarda Civil Municipal de Angra dos Reis, com questões reais da IDIB no padrão do edital e corretor online com a nota pelos pesos da prova.",
                PATH, og="gcm-angra/combo3.jpg", extra_css=CSS) + nav("/concursos/") + f'''
<main>
<section class="board ghero">
  <div class="wrap stack" style="gap:18px">
    <span class="eyebrow">Guarda Civil Municipal de Angra dos Reis · Edital nº 01/2026 · Banca IDIB</span>
    <h1>Simulados <span>GCM Angra</span>: treine com a prova da IDIB antes do dia 24 de janeiro</h1>
    <p class="lead">Dois simulados completos de 60 questões, montados com questões reais da IDIB dentro do conteúdo do edital e na mesma composição da prova. No fim, o corretor online calcula a sua nota com os pesos do edital e mostra se você passaria na objetiva.</p>
    <div class="chips" style="color:var(--chalk)"><span>60 questões cada</span><span>Pesos do edital</span><span>Corretor online</span><span>Português em blocos de texto</span></div>
    <div class="row" style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn" href="#planos">Ver as opções</a><a class="btn line" href="#amostra">Ver uma página</a></div>
  </div>
</section>

<section class="grid-paper" id="planos">
  <div class="wrap stack" style="gap:26px">
    <span class="eyebrow">Escolha a sua opção</span>
    <h2>Quanto mais você treina, mais barato fica</h2>
    {plans}
  </div>
</section>

<section>
  <div class="wrap two">
    <div class="stack" style="gap:16px">
      <span class="eyebrow">Como os simulados foram montados</span>
      <h2>A prova que você vai fazer, com a banca que vai aplicar</h2>
      <ul class="ticks">
        <li><b>Questões reais da IDIB</b>, escolhidas dentro do conteúdo programático deste edital, com prioridade para provas de Guarda Municipal.</li>
        <li><b>Mesma composição da prova</b>: 10 de Português, 5 de Raciocínio Lógico, 20 de Direito Administrativo e Constitucional, 5 de Informática e 20 de Conhecimentos Específicos.</li>
        <li><b>Português em blocos</b>: as questões vêm com o texto da prova original, várias questões sobre o mesmo texto, como no dia.</li>
        <li><b>Legislação de Angra sinalizada</b>: as Leis Municipais nº 412/1995 e nº 2.872/2012 não têm questões publicadas no recorte do edital, nem da IDIB nem de outras bancas. Por isso, 6 das 120 questões são inéditas, no estilo da IDIB, e vêm marcadas como inéditas.</li>
      </ul>
    </div>
    <table class="comp" aria-label="Composição da prova">
      <tr><th>Disciplina</th><th class="c">Questões</th><th class="c">Peso</th><th class="c">Pontos</th></tr>
      <tr><td>Língua Portuguesa</td><td class="c">10</td><td class="c">1</td><td class="c">10</td></tr>
      <tr><td>Raciocínio Lógico-Matemático</td><td class="c">5</td><td class="c">1</td><td class="c">5</td></tr>
      <tr><td>Dir. Administrativo e Constitucional</td><td class="c">20</td><td class="c">1</td><td class="c">20</td></tr>
      <tr><td>Noções de Informática</td><td class="c">5</td><td class="c">1</td><td class="c">5</td></tr>
      <tr><td>Conhecimentos Específicos</td><td class="c">20</td><td class="c">2</td><td class="c">40</td></tr>
      <tr><td><b>Total</b></td><td class="c"><b>60</b></td><td class="c">–</td><td class="c"><b>80</b></td></tr>
    </table>
  </div>
</section>

<section class="plain" style="background:var(--yellow-soft)" id="amostra">
  <div class="wrap two">
    <img src="amostra-simulado.jpg" width="900" height="1274" loading="lazy" alt="Página do Simulado A com questões de Raciocínio Lógico e Direito Administrativo">
    <div class="stack" style="gap:16px">
      <span class="eyebrow">Corretor online</span>
      <h2>Marque as respostas e veja a sua nota na hora</h2>
      <ul class="ticks">
        <li>Faça a prova pelo PDF e marque cada resposta no cartão-resposta online, pelo celular ou pelo computador.</li>
        <li>As marcações ficam salvas: pode pausar e continuar depois. Tem cronômetro para treinar o tempo.</li>
        <li>Ao tocar em <b>Corrigir simulado</b>, você vê acertos e pontos por disciplina, com peso 2 nos Específicos, e se atingiu os mínimos do edital: 40 pontos no total, 1 ponto em cada disciplina de Conhecimentos Gerais e 2 em Específicos.</li>
        <li>O PDF também traz folha de respostas para imprimir e o gabarito com a origem de cada questão.</li>
      </ul>
    </div>
  </div>
</section>

<section>
  <div class="wrap stack" style="gap:22px">
    <div class="stack" style="gap:8px">
      <span class="eyebrow">Aulas grátis da banca</span>
      <h2>Playlist Banca IDIB no YouTube</h2>
      <p class="lead">No canal <a href="{YT}" target="_blank" rel="noopener">Academia Matemática RJ</a>, a playlist Banca IDIB resolve questões de matemática da banca em vídeo, inclusive questões do e-book Quebrando a Banca #1.</p>
    </div>
    <div class="faq stack" style="gap:10px">
      <h2>Dúvidas frequentes</h2>
      <details><summary>Como recebo os simulados?</summary><p>Depois da aprovação do pagamento, a Hotmart libera o acesso na sua área de membros e envia o link por e-mail. Cada simulado vem em PDF, com o link do corretor online.</p></details>
      <details><summary>O Simulado B repete questões do A?</summary><p>Não. São 120 questões diferentes, com textos de Português diferentes.</p></details>
      <details><summary>Por que algumas questões são inéditas?</summary><p>As leis municipais de Angra cobradas no edital não têm questões publicadas no recorte pedido. Para o simulado não ficar sem esse conteúdo, elaborei 6 questões no estilo da IDIB, marcadas como inéditas no caderno e no gabarito.</p></details>
      <details><summary>E se eu não gostar?</summary><p>A compra pela Hotmart tem garantia de 7 dias. Veja também a página de <a href="/trocas/">trocas e devoluções</a>.</p></details>
    </div>
  </div>
</section>

<section class="board">
  <div class="wrap stack" style="gap:16px;text-align:center;align-items:center">
    <span class="eyebrow">Prova em 24 de janeiro de 2027</span>
    <h2 style="color:var(--chalk)">Dois simulados e o e-book por R$ 21,90</h2>
    <p class="lead" style="margin-inline:auto">Ou comece com um simulado por R$ 11,90.</p>
    <div style="display:flex;gap:10px;flex-wrap:wrap;justify-content:center">{buy('ABE', 'Quero o pacote completo')}<a class="btn line" style="color:var(--chalk)" href="#planos">Ver todas as opções</a></div>
  </div>
</section>
</main>
''' + FOOT
