"""Página /jogos/ — jogos educativos no Roblox.
Para atualizar: mude JOGOS abaixo e rode `python3 _fonte/tools/jogos.py` na raiz do repositório.
"aberto": True mostra o link de jogar; False mostra o jogo como teste fechado, sem link.
Regras do Roblox conferidas em 28/12/2026: https://create.roblox.com/docs/production/publishing/kids-and-select"""
import html
e = html.escape
REGRAS = "https://create.roblox.com/docs/production/publishing/kids-and-select"
ESTUDO = "https://doi.org/10.3389/fpsyg.2019.02460"

JOGOS = [
    dict(nome="Xadrez: Nível Zero", tema="Xadrez · do zero", img="xadrez-nivel-zero", lugar=94621027366747, aberto=True,
         desc="Para quem nunca jogou. Em um tabuleiro gigante, 13 lições curtas ensinam o tabuleiro, como cada peça anda, captura, xeque, xeque-mate e roque."),
    dict(nome="Xadrez: Aberturas e Defesas", tema="Xadrez · próximo passo", img="xadrez-aberturas", lugar=114190085761245, aberto=True,
         desc="Para quem já sabe mover as peças. São 16 aberturas e defesas para jogar passo a passo, desafios de tática, um desafio novo por dia e partidas de 3 ou 5 minutos com amigos."),
    dict(nome="Ilha das Formas", tema="Espaço e geometria", img="ilha-das-formas", lugar=138410516824629, aberto=False,
         desc="Tangram, cubos empilhados, dados e espelhos. A criança monta, gira e imagina a figura antes de ver."),
    dict(nome="Detetives da Lógica", tema="Raciocínio lógico", img="detetives-da-logica", lugar=76826897671612, aberto=False,
         desc="Pistas, tabuleiros, caminhos, combinações e jogos de estratégia. Cada caso se resolve pensando, não chutando."),
    dict(nome="Mercado dos Números", tema="Números e medidas", img="mercado-dos-numeros", lugar=103303184437834, aberto=False,
         desc="Balança, troco, relógio, contas, medidas e padrões, em barracas de feira com situações do dia a dia."),
    dict(nome="Corrida do Shinpi", tema="Corrida em família · nome provisório", img="corrida-do-shinpi-capa", lugar=86344658410386, aberto=False,
         desc="Corrida de obstáculos com perguntas nas portas. Cada pessoa escolhe o nível das suas perguntas, e assim adultos e crianças disputam juntos."),
]

CSS = '''
.phero{padding-block:clamp(44px,7vw,80px)}
.phero h1{color:var(--chalk);font-size:clamp(2rem,5vw,3.1rem);max-width:20ch}
.btns{display:flex;gap:10px;flex-wrap:wrap}
.games{display:grid;grid-template-columns:repeat(2,1fr);gap:20px}
.game{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);overflow:hidden;display:flex;flex-direction:column;min-width:0}
.game img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover}
.game .in{padding:20px 22px 22px;display:flex;flex-direction:column;gap:10px;flex:1}
.game p{color:var(--muted)}
.game .btn{align-self:flex-start;margin-top:auto}
.st{align-self:flex-start;font:600 .82rem var(--display);border-radius:999px;padding:4px 12px}
.st.on{background:var(--green-soft);color:var(--green)}
.st.off{background:var(--yellow-soft);color:var(--ink)}
.help{display:grid;grid-template-columns:1fr 1fr;gap:clamp(24px,4vw,48px);align-items:start}
.help>*{min-width:0}
.help ol,.rules{margin:0;padding-left:1.3em;display:flex;flex-direction:column;gap:10px}
.note{border-left:4px solid var(--yellow);background:var(--surface);border-radius:10px;padding:18px 20px;display:flex;flex-direction:column;gap:10px}
.small{font-size:.92rem;color:var(--muted)}
.txt{max-width:74ch;background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:clamp(18px,3vw,26px)}
.base{width:100%;border-collapse:collapse;background:var(--surface);border:1px solid var(--line)}
.base th,.base td{text-align:left;vertical-align:top;padding:14px 16px;border-bottom:1px solid var(--line)}
.base thead th{font:600 .9rem var(--display)}
.base tbody th{font-weight:700;width:26%}
@media (max-width:760px){.games,.help{grid-template-columns:1fr}
 .base,.base tbody,.base tr,.base th,.base td{display:block;width:auto!important}.base thead{display:none}
 .base th,.base td{border-bottom:0;padding:6px 16px}.base tr{border-bottom:1px solid var(--line);padding-block:10px}}
'''

def card(j):
    if j["aberto"]:
        st = '<span class="st on">Aberto · 16 anos ou mais</span>'
        fim = f'<a class="btn" href="https://www.roblox.com/games/{j["lugar"]}" target="_blank" rel="noopener">Jogar no Roblox</a>'
    else:
        st = '<span class="st off">Em teste fechado</span>'
        fim = '<p class="small">Ainda não dá para entrar. O link aparece aqui quando abrir.</p>'
    return (f'<article class="game"><img src="/jogos/{j["img"]}.webp" width="960" height="540" loading="lazy" alt="Imagem do jogo {e(j["nome"])}">'
            f'<div class="in">{st}<h3>{e(j["nome"])}</h3><p class="small">{e(j["tema"])}</p><p>{e(j["desc"])}</p>{fim}</div></article>')

def page(head, nav, foot):
    ab = "".join(card(j) for j in JOGOS if j["aberto"]); fe = "".join(card(j) for j in JOGOS if not j["aberto"])
    return head("Jogos educativos no Roblox: xadrez, lógica e matemática | Rielson Fragoso",
                "Jogos gratuitos no Roblox que ensinam xadrez, lógica e matemática. Veja quais já estão abertos e como ajudar a liberá-los para as crianças.",
                "/jogos/", og="jogos/og.jpg", extra_css=CSS) + nav("/jogos/") + f'''
<main>
<section class="board phero">
  <div class="wrap stack">
    <span class="eyebrow">Jogos no Roblox · Academia Matemática RJ</span>
    <h1>Xadrez, lógica e matemática no jogo que as crianças já abrem</h1>
    <p class="lead">Muita criança passa horas no Roblox. Estou criando jogos gratuitos para que uma parte desse tempo ensine alguma coisa boa. Quem guia é o Shinpi, o ninja da matemática. Os dois primeiros já estão abertos para maiores de 16 anos, e preciso da sua ajuda para que cheguem às crianças.</p>
    <div class="btns"><a class="btn" href="#abertos">Ver os jogos abertos</a><a class="btn line" href="#ajudar">Como ajudar</a></div>
  </div>
</section>

<section id="abertos" style="scroll-margin-top:80px">
  <div class="wrap stack" style="gap:22px">
    <h2>Já dá para jogar</h2>
    <p class="lead">Abertos para quem tem 16 anos ou mais e já verificou a idade no Roblox. A maioria das crianças ainda não consegue entrar.</p>
    <div class="games">{ab}</div>
    <div class="note" id="idades">
      <h3>Adolescentes e adultos também jogam</h3>
      <p>As fases de matemática e lógica nasceram do que se pede a crianças do ensino fundamental 1, mas o interesse não tem idade. Se você gosta de xadrez, de raciocínio lógico ou de matemática, estes jogos também são para você, sozinho ou em família.</p>
      <p>Isso vale ainda mais para o xadrez: dá para aprender do zero já adulto, estudar aberturas e defesas e disputar partidas com amigos. Por enquanto, o acesso no Roblox continua só para quem tem 16 anos ou mais.</p>
    </div>
  </div>
</section>

<section class="plain" id="ajudar" style="scroll-margin-top:80px">
  <div class="wrap stack" style="gap:26px">
    <h2>Jogue para ajudar a abrir às crianças</h2>
    <div class="help">
      <div class="stack">
        <p>O Roblox só libera um jogo para menores de 16 anos depois de uma avaliação. Uma das etapas é ter <b>100 jogadores diferentes, com 16 anos ou mais, em até 60 dias</b>. Isso vale para cada jogo, separadamente.</p>
        <p>Se você é adulto ou tem um filho adolescente, é aqui que você entra:</p>
        <ol>
          <li>Entre no Roblox com a sua conta. Criar uma é grátis.</li>
          <li>Faça a verificação de idade que o próprio Roblox pede.</li>
          <li>Abra um dos dois jogos de xadrez e jogue de verdade, no seu ritmo.</li>
          <li>Gostou? Mostre para outro adulto que também joga.</li>
        </ol>
      </div>
      <div class="note">
        <h3>Nem toda visita conta</h3>
        <p>O Roblox conta só jogadores que considera muito engajados. Ele olha o tempo de conta, o tempo jogado e se a pessoa fez alguma compra na plataforma nos últimos 60 dias, em qualquer jogo.</p>
        <p>Não compre nada por causa disso. Não há nada à venda nos meus jogos, e jogar já ajuda: você me mostra o que está bom e o que precisa melhorar.</p>
        <p class="small">Chegar aos 100 não garante a liberação. Ainda há uma revisão de segurança e outras exigências que são comigo. <a href="{REGRAS}" target="_blank" rel="noopener">Regras do Roblox, em inglês</a>, consultadas em dezembro de 2026.</p>
      </div>
    </div>
  </div>
</section>

<section id="em-teste">
  <div class="wrap stack" style="gap:22px">
    <h2>Em teste, abrem depois</h2>
    <p class="lead">Estes já funcionam, mas por enquanto só entram convidados. Ainda estou testando antes de abrir ao público.</p>
    <div class="games">{fe}</div>
  </div>
</section>

<section class="grid-paper" id="metodo" style="scroll-margin-top:80px">
  <div class="wrap stack" style="gap:26px">
    <h2>De onde vem o conteúdo</h2>
    <div class="stack txt">
      <p>Os jogos de matemática e lógica foram planejados para crianças do 2º ao 5º ano. Antes de criar as fases, o projeto analisou <b>30 provas de olimpíadas de matemática</b> dessa faixa e <b>229 quebra-cabeças</b>, para descobrir quais habilidades elas pedem e onde as crianças costumam se enganar.</p>
      <p>Números e contas aparecem mais, seguidos de formas e espaço. Depois vêm medidas, lógica, equilíbrio, padrões e contagem. Essas habilidades viraram os mapas dos jogos, cada um com uma trilha para começar e outra mais difícil.</p>
      <p>Todos os desafios são originais. As provas serviram só de estudo, e o projeto não tem vínculo com nenhuma olimpíada.</p>
    </div>
    <h3>O que os estudos inspiraram</h3>
    <table class="base">
      <thead><tr><th scope="col">Fonte</th><th scope="col">O que ela mostra</th><th scope="col">Como aparece nos jogos</th></tr></thead>
      <tbody>
        <tr><th scope="row"><a href="{ESTUDO}" target="_blank" rel="noopener">Fanari e outros, 2019</a></th><td>Em 43 crianças italianas do 1º e do 2º ano, a memória de formas e posições andou junto com o desempenho em matemática.</td><td>Fases em que a criança vê a figura, ela some, e é preciso montar de memória.</td></tr>
        <tr><th scope="row">Relatos de aula com tangram</th><td>Professores começam pela sombra da figura e comparam as áreas das peças.</td><td>A Praia do Tangram, na Ilha das Formas, com sombras para preencher.</td></tr>
        <tr><th scope="row">Dissertação sobre olimpíadas na escola</th><td>A proposta parte do que o aluno já sabe e só então chega ao desafio.</td><td>Um exemplo antes de cada ideia nova e fases que ficam difíceis aos poucos.</td></tr>
      </tbody>
    </table>
    <div class="stack txt">
      <p>Nos jogos de xadrez, a criança vê o lance, repete com ajuda e depois joga sozinha. As jogadas foram conferidas com um programa de xadrez. Nos de matemática, um segundo programa refaz as contas para achar respostas erradas.</p>
      <p><b>O que eu não prometo:</b> nota maior. Os estudos ajudam a escolher o que treinar e como explicar, mas nenhum deles testou estes jogos.</p>
    </div>
  </div>
</section>

<section class="plain" id="estudo" style="scroll-margin-top:80px">
  <div class="wrap stack" style="gap:22px">
    <h2>É jogo, e não substitui o estudo</h2>
    <div class="help">
      <div class="stack">
        <p>Mesmo com toda essa base, estes continuam sendo jogos. A proposta não é trocar o estudo por eles.</p>
        <p>Matemática se aprende com leitura, papel e caneta: resolvendo exercícios e provas anteriores, errando, pensando de novo e tentando outra vez. Nenhum jogo faz isso no lugar da criança.</p>
        <p>O jogo entra na hora do lazer, como uma opção mais saudável de entretenimento. A criança se diverte e, ao mesmo tempo, é provocada, no bom sentido, a raciocinar, prestar atenção e se concentrar.</p>
      </div>
      <div class="note">
        <h3>Educativo além da fachada</h3>
        <p>Muito jogo se diz educativo e não faz a criança pensar. Aqui, é preciso raciocinar para avançar.</p>
        <p>Por isso o cuidado com a base de cada fase: são jogos feitos para ajudar a criança a treinar essas habilidades, como complemento do que ela estuda.</p>
      </div>
    </div>
    <div class="btns"><a class="btn" href="#abertos">Jogar agora</a><a class="btn line" href="mailto:academiamatematica.rj@gmail.com?subject=Jogos%20no%20Roblox">Mandar uma opinião</a></div>
  </div>
</section>
</main>
''' + foot
