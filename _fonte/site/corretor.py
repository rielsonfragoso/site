"""Corretor online dos simulados GCM Angra (/corretor/gcm-angra-a/ e -b/).
Só contém o cartão-resposta e o gabarito codificado; as questões ficam no PDF do aluno."""
import json, base64, html
e = html.escape
SIMS_JSON = "/home/claude/gcm/sims.json"
NOMES = {'pt': 'Língua Portuguesa', 'rlm': 'Raciocínio Lógico-Matemático', 'adm': 'Noções de Direito Administrativo e Constitucional',
         'info': 'Noções de Informática', 'esp': 'Conhecimentos Específicos'}
YT = "https://www.youtube.com/@AcademiaMatem%C3%A1ticarj"

CSS = '''
.chero{padding-block:clamp(36px,6vw,64px)}
.chero h1{color:var(--chalk);font-size:clamp(1.8rem,4.6vw,2.8rem)}
.bar{position:sticky;top:58px;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:10px 0}
.bar .wrap{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;justify-content:space-between}
.prog{font-family:var(--display);font-weight:600}
.timer{font-family:var(--display);font-weight:700;font-variant-numeric:tabular-nums;display:flex;gap:8px;align-items:center}
.timer button,.tool{font:600 .85rem var(--display);border:1.5px solid var(--line);background:var(--surface);color:var(--ink);border-radius:999px;padding:6px 12px;cursor:pointer}
.disc{margin-top:28px;padding:0}
.disc h2{font-size:1.15rem;display:flex;flex-wrap:wrap;gap:6px 12px;align-items:baseline}
.disc h2 small{font-family:var(--body);font-weight:400;color:var(--muted);font-size:.9rem}
.sheet{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:8px 22px;margin-top:12px}
.row{display:flex;align-items:center;gap:8px;padding:6px 8px;border-radius:10px;border:1px solid transparent}
.row .n{font-family:var(--display);font-weight:700;width:2.2em;text-align:right}
.row button{flex:0 0 auto;width:36px;height:36px;border-radius:50%;border:1.5px solid var(--navy);background:var(--surface);color:var(--ink);font:700 .9rem var(--display);cursor:pointer;padding:0}
.row button:hover{border-color:var(--yellow)}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]) .row button{border-color:var(--chalk-dim)}}
:root[data-theme="dark"] .row button{border-color:var(--chalk-dim)}
.row button[aria-pressed="true"]{background:var(--yellow);border-color:var(--yellow);color:#1B2A4E;box-shadow:0 0 0 3px color-mix(in srgb,var(--yellow) 35%,transparent);transform:scale(1.06)}
.row.ok{background:var(--green-soft);border-color:var(--green)}
.row.bad{background:color-mix(in srgb,var(--red) 12%,transparent);border-color:var(--red)}
.row.blank{border-color:var(--line)}
.row button.right{outline:3px solid var(--green);outline-offset:1px}
.row .tag{flex:0 0 auto;font-size:.75rem;font-weight:700;color:#8A4B00;background:#FFF1D0;border-radius:6px;padding:1px 6px}
.actions{display:flex;flex-wrap:wrap;gap:10px;margin:34px 0 10px}
.actions .btn{border:0;cursor:pointer;font-size:1rem}
.res{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:clamp(18px,3vw,28px);margin-top:14px;scroll-margin-top:120px}
.res table{width:100%;border-collapse:collapse;margin-top:12px;font-size:.95rem}
.res th,.res td{text-align:left;padding:8px 6px;border-bottom:1px solid var(--line)}
.res td.c,.res th.c{text-align:center}
.verdict{font-family:var(--display);font-weight:700;font-size:1.25rem;padding:12px 16px;border-radius:12px;margin-top:8px}
.verdict.ok{background:var(--green-soft);color:var(--green)}
.verdict.no{background:color-mix(in srgb,var(--red) 12%,transparent);color:var(--red)}
.big{font-family:var(--display);font-size:2.4rem;font-weight:700;line-height:1}
.note{font-size:.9rem;color:var(--muted)}
.rate{background:var(--surface);border:1.5px solid var(--yellow);border-radius:var(--r);padding:clamp(18px,3vw,28px);margin-top:18px}
.stars{display:flex;gap:6px;margin:10px 0}
.stars button{font-size:2rem;line-height:1;background:none;border:0;cursor:pointer;color:var(--line);padding:2px}
.stars button.on{color:var(--yellow)}
.rate textarea{width:100%;min-height:90px;border:1px solid var(--line);border-radius:12px;padding:10px 12px;font:inherit;background:var(--bg);color:var(--ink)}
.rate .acts{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}.who{display:grid;gap:6px;max-width:520px;margin-top:30px}.who label{font:600 .88rem var(--display)}.who input{font:inherit;border:1.5px solid var(--line);border-radius:10px;padding:10px 12px;background:var(--surface);color:var(--ink)}
@media (max-width:520px){.row button{width:32px;height:32px}.sheet{grid-template-columns:1fr}}
'''


def page(head, nav, FOOT, sim, WA_NUM="5521964446262", EMAIL="academiamatematica.rj@gmail.com"):
    D = json.load(open(SIMS_JSON))[sim]
    items = D['items']
    key = ''.join(it['gab'] for it in items)
    salt = 'amrj-gcm-' + sim
    enc = base64.b64encode(bytes(ord(c) ^ ord(salt[i % len(salt)]) for i, c in enumerate(key))).decode()
    meta = [{'n': it['n'], 'd': it['disc'], 'k': len(it['alts']), 'i': it['origem'] == 'inedita'} for it in items]
    other = 'b' if sim == 'A' else 'a'
    blocks = []
    for d in ['pt', 'rlm', 'adm', 'info', 'esp']:
        its = [it for it in items if it['disc'] == d]
        rows = ''.join(
            f'<div class="row" id="r{it["n"]}"><span class="n">{it["n"]:02d}</span>' +
            ''.join(f'<button type="button" data-q="{it["n"]}" data-a="{L}" aria-pressed="false" aria-label="Questão {it["n"]}, alternativa {L}">{L}</button>' for L in 'ABCDE'[:len(it['alts'])]) +
            ('<span class="tag">inédita</span>' if it['origem'] == 'inedita' else '') + '</div>' for it in its)
        blocks.append(f'<section class="disc" aria-labelledby="h-{d}"><h2 id="h-{d}">{NOMES[d]} <small>questões {its[0]["n"]:02d} a {its[-1]["n"]:02d} · peso {its[0]["peso"]:.0f} {"ponto" if its[0]["peso"] == 1 else "pontos"} por acerto</small></h2><div class="sheet">{rows}</div></section>')
    js = '''<script>
(function(){
var SIM="__SIM__", ENC="__ENC__", SALT="__SALT__", META=__META__;
var NOMES={pt:"Língua Portuguesa",rlm:"Raciocínio Lógico-Matemático",adm:"Dir. Administrativo e Constitucional",info:"Informática",esp:"Conhecimentos Específicos"};
var PESO={pt:1,rlm:1,adm:1,info:1,esp:2}, MIN={pt:1,rlm:1,adm:1,info:1,esp:2};
var KEY="amrj-gcm-angra-"+SIM, ans={}, start=null, acc=0, tick=null;
function load(){try{var s=JSON.parse(localStorage.getItem(KEY)||"{}");ans=s.ans||{};acc=s.acc||0;}catch(e){}}
function save(){try{localStorage.setItem(KEY,JSON.stringify({ans:ans,acc:elapsed()}));}catch(e){}}
function gab(){var b=atob(ENC),o="";for(var i=0;i<b.length;i++)o+=String.fromCharCode(b.charCodeAt(i)^SALT.charCodeAt(i%SALT.length));return o;}
function paint(){document.querySelectorAll(".row button").forEach(function(b){b.setAttribute("aria-pressed",ans[b.dataset.q]===b.dataset.a?"true":"false");});
 var n=Object.keys(ans).length;document.getElementById("prog").textContent=n+" de 60 marcadas";}
document.querySelectorAll(".row button").forEach(function(b){b.addEventListener("click",function(){
 var q=b.dataset.q; if(ans[q]===b.dataset.a) delete ans[q]; else ans[q]=b.dataset.a; save(); paint();});});
function elapsed(){return acc+(start?Math.floor((Date.now()-start)/1000):0);}
function fmt(s){var h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=s%60;return h+":"+(m<10?"0":"")+m+":"+(x<10?"0":"")+x;}
function show(){document.getElementById("clock").textContent=fmt(elapsed());}
document.getElementById("tbtn").addEventListener("click",function(){
 if(start){acc=elapsed();start=null;clearInterval(tick);this.textContent="Continuar";}
 else{start=Date.now();tick=setInterval(show,1000);this.textContent="Pausar";}
 save();show();});
document.getElementById("clear").addEventListener("click",function(){
 if(!window.confirm||confirm("Apagar todas as marcações deste simulado?")){ans={};acc=0;start=null;clearInterval(tick);
 document.getElementById("tbtn").textContent="Iniciar";save();paint();show();document.getElementById("res").hidden=true;
 document.querySelectorAll(".row").forEach(function(r){r.className="row";});document.querySelectorAll(".row button").forEach(function(b){b.classList.remove("right");});}});
document.getElementById("fix").addEventListener("click",function(){
 var g=gab(), por={}, tot=0, ac=0;
 Object.keys(PESO).forEach(function(d){por[d]={q:0,a:0,p:0};});
 META.forEach(function(m,i){var r=document.getElementById("r"+m.n),c=g[i],a=ans[m.n];por[m.d].q++;
  r.className="row "+(!a?"blank":(a===c?"ok":"bad"));
  r.querySelectorAll("button").forEach(function(b){b.classList.toggle("right",b.dataset.a===c);});
  if(a===c){por[m.d].a++;por[m.d].p+=PESO[m.d];tot+=PESO[m.d];ac++;}});
 var cg=["pt","rlm","adm","info"], okMin=true, rows="";
 Object.keys(PESO).forEach(function(d){var p=por[d],ok=p.p>=MIN[d];if(!ok)okMin=false;
  rows+="<tr><td>"+NOMES[d]+"</td><td class='c'>"+p.a+"/"+p.q+"</td><td class='c'>"+p.p+"</td><td class='c'>"+(ok?"✓":"✗ mín. "+MIN[d])+"</td></tr>";});
 var aprov=tot>=40&&okMin;
 var h="<p class='eyebrow'>Resultado · Simulado "+SIM+"</p><div style='display:flex;gap:28px;flex-wrap:wrap;align-items:flex-end;margin-top:8px'><div><div class='big'>"+tot+"<span style='font-size:1.1rem;color:var(--muted)'> / 80 pontos</span></div><div class='note'>"+ac+" acertos em 60 questões · tempo "+fmt(elapsed())+"</div></div></div>"+
  "<div class='verdict "+(aprov?"ok":"no")+"'>"+(aprov?"Pelos critérios do edital, você seria aprovado(a) na prova objetiva.":"Pelos critérios do edital, você ainda não seria aprovado(a) na prova objetiva.")+"</div>"+
  "<table><tr><th>Disciplina</th><th class='c'>Acertos</th><th class='c'>Pontos</th><th class='c'>Mínimo</th></tr>"+rows+"<tr><td><b>Total</b></td><td class='c'><b>"+ac+"/60</b></td><td class='c'><b>"+tot+"</b></td><td class='c'>"+(tot>=40?"✓":"✗ mín. 40")+"</td></tr></table>"+
  "<p class='note' style='margin-top:12px'>Critérios do item 14.6 do edital: mínimo de 40 pontos (50%), de 1 ponto em cada disciplina de Conhecimentos Gerais e de 2 pontos em Conhecimentos Específicos. Na folha acima, verde é acerto, vermelho é erro e o contorno verde marca a alternativa correta.</p>";
 h+="<p style='margin-top:14px'><a href='#avaliar'><b>Gostou? Avalie o simulado →</b></a></p>";var res=document.getElementById("res");res.innerHTML=h;res.hidden=false;rlinks();res.scrollIntoView({behavior:"smooth"});report(por,tot,ac,aprov);});

function nm(){var x=document.getElementById("snome");return x?x.value.trim():"";}function ct(){var x=document.getElementById("scont");return x?x.value.trim():"";}try{var sv=JSON.parse(localStorage.getItem(KEY+"-who")||"{}");if(sv.n)document.getElementById("snome").value=sv.n;if(sv.c)document.getElementById("scont").value=sv.c;}catch(e){}function post(d){return fetch("https://formsubmit.co/ajax/academiamatematica.rj@gmail.com",{method:"POST",headers:{"Content-Type":"application/json","Accept":"application/json"},body:JSON.stringify(d)});}function report(por,tot,ac,aprov){try{localStorage.setItem(KEY+"-who",JSON.stringify({n:nm(),c:ct()}));}catch(e){} var sig=SIM+"|"+tot+"|"+ac+"|"+Object.keys(ans).length;try{if(localStorage.getItem(KEY+"-sent")===sig)return;}catch(e){} var d={_subject:"Simulado "+SIM+" GCM Angra corrigido: "+tot+"/80 pontos"+(nm()?" · "+nm():""),_template:"table",_captcha:"false", simulado:"GCM Angra dos Reis · Simulado "+SIM,pontos:tot+" de 80",acertos:ac+" de 60",respondidas:Object.keys(ans).length+" de 60", aprovado_pelos_criterios:aprov?"sim":"não",tempo_de_prova:(elapsed()>0?fmt(elapsed()):"não cronometrado"),nome:nm()||"(não informado)",contato:ct()||"(não informado)",corrigido_em:new Date().toLocaleString("pt-BR")}; Object.keys(por).forEach(function(k){d[NOMES[k]]=por[k].a+"/"+por[k].q+" acertos ("+por[k].p+" pts)";}); post(d).then(function(r){if(r.ok){try{localStorage.setItem(KEY+"-sent",sig);}catch(e){}}}).catch(function(){});}var stars=0;function rmsg(){var r=document.getElementById("res"),nota=r.hidden?"":(" | Resultado: "+(r.querySelector(".big")?r.querySelector(".big").textContent.replace(/\\s+/g," "):""));
 return "Avaliação do Simulado "+SIM+" · GCM Angra (IDIB)\\nNota: "+(stars?("★".repeat(stars)+" ("+stars+"/5)"):"sem nota")+nota+"\\n"+(document.getElementById("rtxt").value||"");}
function rlinks(){var m=rmsg();document.getElementById("rwa").href="https://wa.me/__WA__?text="+encodeURIComponent(m);
 document.getElementById("rmail").href="mailto:__EMAIL__?subject="+encodeURIComponent("Avaliação do Simulado "+SIM+" GCM Angra")+"&body="+encodeURIComponent(m);}
document.querySelectorAll(".stars button").forEach(function(b){b.addEventListener("click",function(){stars=+b.dataset.s;
 document.querySelectorAll(".stars button").forEach(function(x){x.classList.toggle("on",+x.dataset.s<=stars);x.setAttribute("aria-checked",+x.dataset.s===stars?"true":"false");});rlinks();});});
document.getElementById("rtxt").addEventListener("input",rlinks);rlinks();document.getElementById("rsend").addEventListener("click",function(){var b=this;if(!stars&&!document.getElementById("rtxt").value.trim()){b.textContent="Escolha uma nota ou escreva algo";return;} b.disabled=true;b.textContent="Enviando…";var r=document.getElementById("res"); post({_subject:"Avaliação do Simulado "+SIM+" GCM Angra: "+(stars?stars+"/5":"sem nota")+(nm()?" · "+nm():""),_template:"table",_captcha:"false", simulado:"GCM Angra dos Reis · Simulado "+SIM,nota:stars?stars+" de 5":"sem nota",comentario:document.getElementById("rtxt").value.trim()||"(sem comentário)", resultado:(!r.hidden&&r.querySelector(".big"))?r.querySelector(".big").textContent.replace(/ +/g," "):"(não corrigiu ainda)",nome:nm()||"(não informado)",contato:ct()||"(não informado)",enviado_em:new Date().toLocaleString("pt-BR")}) .then(function(x){if(!x.ok)throw 0;document.getElementById("rok").hidden=false;b.textContent="Avaliação enviada";}) .catch(function(){b.disabled=false;b.textContent="Não foi possível enviar. Use o WhatsApp ao lado";});});
load();paint();show();
})();
</script>'''.replace('__SIM__', sim).replace('__ENC__', enc).replace('__SALT__', salt).replace('__META__', json.dumps(meta)).replace('__WA__', WA_NUM).replace('__EMAIL__', EMAIL)
    out = head(f"Corretor do Simulado {sim} · GCM Angra dos Reis (IDIB) | Rielson Fragoso",
               f"Cartão-resposta com correção automática do Simulado {sim} da GCM Angra dos Reis, com os pesos do edital.",
               f"/corretor/gcm-angra-{sim.lower()}/", extra_css=CSS)
    out = out.replace('<meta name="viewport"', '<meta name="robots" content="noindex, nofollow">\n<meta name="viewport"', 1)
    return out + nav("/concursos/") + f'''
<main>
<section class="board chero"><div class="wrap stack" style="gap:12px">
  <span class="eyebrow">Corretor online · Simulado {sim} · GCM Angra dos Reis · IDIB</span>
  <h1>Marque suas respostas e corrija na hora</h1>
  <p class="lead">Faça a prova pelo PDF e marque aqui cada resposta. As marcações ficam salvas neste aparelho e navegador. Ao terminar, toque em <b>Corrigir simulado</b>: a nota sai com os pesos do edital (1 ponto em Conhecimentos Gerais, 2 pontos em Específicos).</p>
</div></section>
<div class="bar"><div class="wrap"><span class="prog" id="prog" aria-live="polite">0 de 60 marcadas</span>
<span class="timer">Cronômetro <span id="clock">0:00:00</span><button type="button" id="tbtn">Iniciar</button></span></div></div>
<div class="wrap">
{"".join(blocks)}
<div class="who"><label for="snome">Seu nome (opcional)</label><input id="snome" maxlength="60" autocomplete="name" placeholder="Ex.: Ana S."><label for="scont">WhatsApp ou e-mail (opcional)</label><input id="scont" maxlength="80" placeholder="Para eu perguntar depois como foi na prova real"><p class="note">Ao corrigir, seu resultado (pontos por disciplina e tempo de prova) é enviado para mim, Rielson, para eu acompanhar se o simulado está ajudando. Nome e contato são opcionais e nunca são publicados.</p></div><div class="actions"><button type="button" class="btn" id="fix">Corrigir simulado</button><button type="button" class="tool" id="clear">Apagar marcações</button></div>
<div class="res" id="res" hidden aria-live="polite"></div>
<section class="rate" id="avaliar" aria-labelledby="h-rate"><h2 id="h-rate" style="font-size:1.2rem">Avalie o Simulado {sim}</h2>
<p class="note">Sua opinião me ajuda a melhorar os próximos simulados. Leva 30 segundos.</p>
<div class="stars" role="radiogroup" aria-label="Nota de 1 a 5">{"".join(f'<button type="button" data-s="{i}" role="radio" aria-checked="false" aria-label="{i} estrela{"s" if i>1 else ""}">★</button>' for i in range(1,6))}</div>
<label for="rtxt" class="note">O que achou? O que posso melhorar? (opcional)</label>
<textarea id="rtxt" placeholder="Ex.: nível das questões, corretor, layout do PDF..."></textarea>
<div class="acts"><button type="button" class="btn" id="rsend">Enviar avaliação</button><a class="btn line" id="rwa" href="#" target="_blank" rel="noopener">Enviar pelo WhatsApp</a><a class="btn line" id="rmail" href="#">Enviar por e-mail</a></div><p class="note" id="rok" hidden role="status"><b>Obrigado!</b> Sua avaliação chegou para mim.</p></section>
<div class="res" style="background:var(--yellow-soft);border-color:transparent">
<p><b>Continue treinando.</b> O <a href="/gcm-angra/">Simulado {other.upper()} e o e-book Quebrando a Banca #1 · IDIB</a> seguem o mesmo padrão. No YouTube, a <a href="{YT}" target="_blank" rel="noopener">playlist Banca IDIB</a> resolve questões de matemática da banca.</p></div>
<p class="note" style="margin:18px 0 40px">Este cartão-resposta é de uso exclusivo de quem comprou o simulado. As questões ficam no PDF recebido pela Hotmart.</p>
</div>
</main>
{js}
''' + FOOT
