"""Landing page /quebrando-a-banca-idib/ · e-book Quebrando a Banca #1 (IDIB · Matemática)."""
import html
e = html.escape

CHECKOUT = "https://pay.hotmart.com/N99667620R?off=lbkhnbxp"
YT = "https://www.youtube.com/@AcademiaMatem%C3%A1ticarj"
PATH = "/quebrando-a-banca-idib/"

CAPS = [("01", "Geometria Plana", "30 questões"), ("02", "Funções", "12 questões"), ("03", "Trigonometria", "2 questões"),
        ("04", "Números Complexos", "2 questões"), ("05", "Análise Combinatória", "3 questões"), ("06", "Polinômios", "2 questões")]

CSS = '''
.ihero{padding-block:clamp(44px,7vw,84px)}
.ihero .top{display:grid;grid-template-columns:1.25fr .9fr;gap:clamp(24px,5vw,56px);align-items:center}
.ihero h1{color:var(--chalk);font-size:clamp(2.1rem,5.4vw,3.4rem)}
.ihero h1 span{color:var(--yellow)}
.ihero .cover{width:100%;max-width:400px;justify-self:center;border-radius:12px;box-shadow:0 18px 40px rgba(0,0,0,.35);transform:rotate(1.5deg)}
.price{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}
.price b{font-family:var(--display);font-size:2.3rem;color:var(--yellow);line-height:1}
.price small{color:var(--chalk-dim);font-size:.95rem}
.row{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips span{font:600 .85rem var(--display);border:1.5px solid currentColor;border-radius:999px;padding:5px 12px;opacity:.9}
.caps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.caps li{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:18px;display:flex;gap:14px;align-items:center;min-width:0}
.caps b{font-family:var(--display);font-size:1.6rem;color:var(--green);min-width:2ch}
.caps span{display:block;color:var(--muted);font-size:.9rem}
.vers{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.ver{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:clamp(18px,3vw,26px);display:flex;flex-direction:column;gap:12px;min-width:0}
.ver p{color:var(--muted)}
.tag{align-self:flex-start;font:700 .75rem var(--display);letter-spacing:.08em;text-transform:uppercase;background:var(--yellow-soft);color:var(--ink);padding:4px 10px;border-radius:999px}
.shot{border:1px solid var(--line);border-radius:10px;width:100%;display:block;background:#fff}
.pair{display:grid;grid-template-columns:1fr;gap:14px}
.pair figure{margin:0;display:flex;flex-direction:column;gap:6px;min-width:0}
.pair figcaption,.ver figcaption{font-size:.82rem;color:var(--muted)}
.ticks{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:12px 24px}
.ticks li{padding-left:30px;position:relative}
.ticks li::before{content:"✓";position:absolute;left:0;top:0;font-family:var(--display);font-weight:700;color:var(--green);font-size:1.1rem}
.prof{display:grid;grid-template-columns:auto 1fr;gap:22px;align-items:center}
.prof .av{width:92px;height:92px;border-radius:22px;background:var(--navy);color:var(--yellow);border:3px solid var(--yellow);display:grid;place-items:center;font:700 2rem var(--display)}
.faq details{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:14px 18px}
.faq summary{font-family:var(--display);font-weight:600;cursor:pointer}
.faq details p{color:var(--muted);margin-top:8px}
.final{text-align:center;align-items:center}
.final .lead{margin-inline:auto}
@media (max-width:860px){.ihero .top{grid-template-columns:1fr}.ihero .cover{max-width:300px;order:-1}
 .caps{grid-template-columns:1fr 1fr}.vers{grid-template-columns:1fr}}
@media (max-width:560px){.caps,.ticks,.pair{grid-template-columns:1fr}.prof{grid-template-columns:1fr}}
'''

LD = f'''<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Product","name":"Quebrando a Banca #1 · IDIB · Matemática",
"description":"E-book com 51 questões de matemática da banca IDIB resolvidas passo a passo, em versão manuscrita e versão redigitada com navegação clicável.",
"image":"https://rielsonfragoso.com.br{PATH}capa.jpg","brand":{{"@type":"Brand","name":"Academia Matemática RJ"}},
"offers":{{"@type":"Offer","price":"9.90","priceCurrency":"BRL","availability":"https://schema.org/InStock","url":"https://rielsonfragoso.com.br{PATH}"}}}}</script>'''


def page(head, nav, FOOT, src):
    buy = e(src(CHECKOUT, "site_lp_idib"))
    caps = "".join(f'<li><b>{n}</b><div><strong>{e(t)}</strong><span>{e(q)}</span></div></li>' for n, t, q in CAPS)
    btn = f'<a class="btn" href="{buy}" target="_blank" rel="noopener">Comprar por R$ 9,90</a>'
    return head("Quebrando a Banca #1 · IDIB · 51 questões de matemática comentadas | Rielson Fragoso",
                "E-book com 51 questões de matemática da banca IDIB resolvidas passo a passo. Versão manuscrita e versão redigitada com resolução escondida até você clicar. R$ 9,90.",
                PATH, og="quebrando-a-banca-idib/capa.jpg", extra_css=CSS) + nav("/concursos/") + LD + f'''
<main>
<section class="board ihero">
  <div class="wrap top">
    <div class="stack" style="gap:18px">
      <span class="eyebrow">E-book · Banca IDIB · Matemática · 2ª edição</span>
      <h1>Quebrando a Banca <span>#1</span>: 51 questões da IDIB resolvidas passo a passo</h1>
      <p class="lead">Questões reais de provas da IDIB, de 2018 a 2024, organizadas por assunto e resolvidas por mim do jeito que eu explico em aula. Agora com duas versões no mesmo produto.</p>
      <div class="chips" style="color:var(--chalk)"><span>51 questões</span><span>6 capítulos</span><span>2 versões</span><span>Gabarito clicável</span></div>
      <div class="price"><b>R$ 9,90</b><small>acesso imediato · cartão, boleto ou Pix · pagamento pela Hotmart</small></div>
      <div class="row">{btn}<a class="btn line" href="#amostra">Ver uma amostra</a></div>
    </div>
    <img class="cover" src="capa.jpg" width="800" height="800" alt="Capa do e-book Quebrando a Banca, Banca IDIB, Matemática">
  </div>
</section>

<section class="grid-paper">
  <div class="wrap stack" style="gap:22px">
    <span class="eyebrow">O que tem dentro</span>
    <h2>Os assuntos que a IDIB mais cobra em matemática</h2>
    <p class="lead">Mais da metade do e-book é Geometria Plana, porque é o assunto que mais aparece nas provas da banca.</p>
    <ol class="caps">{caps}</ol>
  </div>
</section>

<section id="amostra">
  <div class="wrap stack" style="gap:22px">
    <span class="eyebrow">Duas versões, o mesmo conteúdo</span>
    <h2>Escolha o jeito que você prefere estudar</h2>
    <p class="lead">As resoluções são minhas, feitas à mão. Na versão redigitada, a IA só ajudou a digitar e redesenhar as figuras; a explicação é a mesma.</p>
    <div class="vers">
      <article class="ver">
        <span class="tag">Versão original</span>
        <h3>Resoluções manuscritas</h3>
        <p>A questão e, logo abaixo, a minha resolução à mão, com os desenhos e esquemas que faço no quadro.</p>
        <figure style="margin:0"><img class="shot" src="amostra-manuscrita.jpg" width="1100" height="777" loading="lazy" alt="Página da versão manuscrita: questão 01 com a resolução escrita à mão"><figcaption>Questão 01 · versão manuscrita</figcaption></figure>
      </article>
      <article class="ver">
        <span class="tag">Nova · Versão redigitada</span>
        <h3>Sem spoiler do gabarito</h3>
        <p>Enunciados e resoluções digitados, figuras redesenhadas. Você tenta a questão e só depois clica em <b>Ver resolução</b>; um botão leva de volta ao enunciado.</p>
        <div class="pair">
          <figure><img class="shot" src="amostra-questao.jpg" width="1100" height="778" loading="lazy" alt="Página da versão redigitada com o enunciado da questão 01 e o botão Ver resolução"><figcaption>1 · Você tenta a questão</figcaption></figure>
          <figure><img class="shot" src="amostra-resolucao.jpg" width="1100" height="778" loading="lazy" alt="Página da versão redigitada com a resolução comentada da questão 01"><figcaption>2 · Clica e vê a resolução</figcaption></figure>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="plain" style="background:var(--yellow-soft)">
  <div class="wrap stack" style="gap:22px">
    <span class="eyebrow">Para quem é</span>
    <h2>Feito para quem vai fazer prova da IDIB</h2>
    <ul class="ticks">
      <li>Quem vai fazer concurso da IDIB: prefeituras, câmaras, conselhos e guardas municipais</li>
      <li>Quem tem dificuldade em matemática e quer explicação clara, sem enrolação</li>
      <li>Quem quer conhecer o padrão da banca, inclusive os erros dela: duas questões trazem a fundamentação para pedido de anulação</li>
      <li>Quem gosta de ver a resolução em vídeo: a playlist <b>Banca IDIB</b> no YouTube complementa o e-book</li>
    </ul>
  </div>
</section>

<section>
  <div class="wrap stack" style="gap:30px">
    <div class="prof">
      <div class="av" aria-hidden="true">RF</div>
      <div class="stack" style="gap:8px">
        <span class="eyebrow">Quem resolveu as questões</span>
        <h2>Rielson Fragoso</h2>
        <p class="lead">Professor de Matemática para concursos e criador da Academia Matemática RJ. Resolvo questões de banca no <a href="{YT}" target="_blank" rel="noopener">canal do YouTube</a> e monto simulados a partir do edital.</p>
      </div>
    </div>
    <div class="faq stack" style="gap:10px">
      <h2>Dúvidas frequentes</h2>
      <details><summary>Como recebo o e-book?</summary><p>Logo depois que o pagamento é aprovado, a Hotmart libera o acesso na sua área de membros e envia o link por e-mail. As duas versões vêm em PDF.</p></details>
      <details><summary>Funciona no celular?</summary><p>Sim. Os botões “Ver resolução” e “Voltar à questão” funcionam nos leitores de PDF do computador, do tablet e do celular.</p></details>
      <details><summary>E se eu não gostar?</summary><p>A compra pela Hotmart tem garantia de 7 dias. Veja também a página de <a href="/trocas/">trocas e devoluções</a>.</p></details>
      <details><summary>Serve para o concurso da Guarda Municipal de Angra dos Reis?</summary><p>Serve como treino de matemática no padrão da IDIB, que é a banca desse concurso. Ele não cobre o edital inteiro.</p></details>
    </div>
  </div>
</section>

<section class="board">
  <div class="wrap stack final" style="gap:18px">
    <span class="eyebrow">Quebrando a Banca #1 · IDIB</span>
    <h2 style="color:var(--chalk)">51 questões comentadas por menos que um lanche</h2>
    <p class="lead">Duas versões, gabarito clicável e acesso imediato.</p>
    <div class="price" style="justify-content:center"><b>R$ 9,90</b></div>
    <div class="row" style="justify-content:center">{btn}<a class="btn line" style="color:var(--chalk)" href="/concursos/">Ver outros materiais</a></div>
  </div>
</section>
</main>
''' + FOOT
