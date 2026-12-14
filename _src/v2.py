"""Página inicial v2 (prévia premium): reaproveita textos e dados de index.tpl.html."""
import re, os
HERE = os.path.dirname(os.path.abspath(__file__))

def grab(tpl, sid, start, end):
    sec = tpl[tpl.index(f'id="{sid}"'):]
    sec = sec[:sec.index("</section>")]
    a = sec.index(start); b = sec.index(end, a) if end else len(sec)
    return sec[a:b]

def index2(tpl):
    from build import head2, header2, footer2
    data = open(os.path.join(HERE, "v2_data.js")).read()
    layers = re.findall(r'<div class="layer(?: y)?"><h3>(.*?)</h3><p>(.*?)</p></div>', grab(tpl, "filosofia", '<div class="layers">', None))
    princ = "".join(f'<div><i>{k+1:02d}</i><h3>{t}</h3><p>{p}</p></div>' for k, (t, p) in enumerate(layers))
    lockers = grab(tpl, "cincops", '<div class="lockers">', None).rstrip()
    lockers = lockers[:lockers.rindex("</div>")]  # fecha .wrap
    cyc = grab(tpl, "semana", '<div class="cyc">', None); cyc = cyc[:cyc.rindex("</div>")]
    kit = re.search(r'<p class="kit">(.*?)</p>', tpl).group(1)
    jhead = re.search(r'id="jornada".*?<div class="head"><h2>(.*?)</h2><p>(.*?)</p>', tpl, re.S).groups()
    steps = grab(tpl, "jornada", '<div class="steps">', None); steps = steps[:steps.rindex("</div>")]
    form = grab(tpl, "plano", '<div class="form">', '<p class="note">')
    pnote = re.search(r'id="plano".*?<p class="note">(.*?)</p>', tpl, re.S).group(1)
    two = grab(tpl, "ritmos", '<div class="two">', None); two = two[:two.rindex("</div>")]
    chap = lambda no, h, p: f'<div class="chap"><div><span class="no">{no}</span><h2>{h}</h2></div><p>{p}</p></div>'
    body = f"""
<main>
<section class="h2x"><div class="wrap">
<div>
<span class="eyebrow">Uptalk · Escola do Imigrante</span>
<h1>Inglês para resolver a vida nos EUA, uma missão por aula</h1>
<p class="lead">Um currículo para turmas ao vivo de até 6 adultos. Quatro faixas de nível, seis módulos por faixa e aulas que se sustentam sozinhas: quem falta perde uma situação, não a base.</p>
<div class="acts"><a class="btn solid" href="#curriculo">Explorar o currículo</a><a class="btn" href="apresentacao.html">Ver a apresentação</a></div>
</div>
<nav aria-label="Capítulos"><span class="toc-h">Nesta proposta</span><ol class="toc">
<li><a href="#metodo"><i>01</i><b>Método</b><small>Filosofia e 5 Ps</small></a></li>
<li><a href="#curriculo"><i>02</i><b>Currículo</b><small>Faixas e módulos</small></a></li>
<li><a href="#semana"><i>03</i><b>A semana</b><small>Learn, Link, Live</small></a></li>
<li><a href="#aluno"><i>04</i><b>O aluno</b><small>Jornada e plano</small></a></li>
</ol></nav>
<div class="kpis"><div><b>4</b><span>faixas, do zero ao B1</span></div><div><b>24</b><span>módulos de 4 semanas</span></div><div><b>192</b><span>aulas ao vivo de 60 min</span></div><div><b>384 h+</b><span>na jornada completa</span></div></div>
</div></section>

<section class="s" id="metodo"><div class="wrap">
{chap("01 · Método", "Como a gente acredita que se aprende inglês", "Duas camadas. A filosofia da Giulia explica como o inglês é adquirido. Os 5 Ps explicam o que faz alguém de fato chegar lá.")}
<div class="sublabel">A base · filosofia da Giulia</div>
<div class="princ">{princ}</div>
<p class="credit">Apoiada na pesquisa de Stephen Krashen, no TPRS de Blaine Ray e no Story-Listening de Beniko Mason.</p>
<div class="sublabel" id="cincops">O caminho · os 5 Ps</div>
{lockers}
</div></section>

<section class="s" id="curriculo"><div class="wrap">
{chap("02 · Currículo", "Quatro faixas, seis módulos, oito aulas", "Só a faixa tem ordem obrigatória. Dentro dela os módulos giram, e o aluno novo entra no começo de qualquer um. Escolha uma faixa e um módulo para ver as aulas.")}
<div class="ftabs" role="tablist" aria-label="Faixas" id="ftabs"></div>
<div class="xp" role="tabpanel" id="xp">
<div class="xl"><p class="flead" id="flead"></p><dl id="fdl"></dl><ul class="mlist" id="mlist" aria-label="Módulos"></ul></div>
<div class="xr" aria-live="polite"><div class="mhead"><div><span class="meta" id="mmeta"></span><h3 id="mname"></h3></div><a class="btn" id="mlink" href="#"></a></div>
<p class="core2" id="mcore"></p>
<div class="weeks" id="weeks"></div>
<div class="trio" id="trio"></div>
<p class="xnote" id="xnote"></p></div>
</div>
</div></section>

<section class="s" id="semana"><div class="wrap">
{chap("03 · A semana", "Learn It, Link It, Live It", "O conteúdo novo chega antes da aula, o tempo do grupo vai para praticar, e a semana termina com o inglês usado de verdade.")}
{cyc}
<div class="sublabel" id="aula">Dentro da aula de 60 minutos · 35 de prática em grupo</div>
<div id="lesson"></div>
<p class="kit">{kit}</p>
</div></section>

<section class="s" id="aluno"><div class="wrap">
{chap("04 · O aluno", "A aula é em grupo; a atenção é individual", "O aluno sempre sabe onde está, o que falta e quanto estuda por semana. O plano sai do formulário de entrada.")}
<div class="sublabel">Jornada</div>
{steps}
<p class="kit">{jhead[1]}</p>
<div class="sublabel" id="plano">Plano individual</div>
{form}
<p class="note">{pnote}</p>
<div class="sublabel" id="ritmos">Ritmos diferentes na mesma turma</div>
{two}
</div></section>

<section class="band"><div class="wrap">
<span class="eyebrow" style="color:var(--yel)">Próximo passo</span>
<h2>Validar a Faixa 1 antes de escalar para as outras</h2>
<p>A Faixa 1 já está detalhada aula por aula, com Learn It, roteiro do Link It, telas e missão Live It. O resto das faixas segue o mesmo modelo depois da validação.</p>
<div class="acts"><a class="btn solid" style="background:#fff;color:var(--navy);border-color:#fff" href="faixas/faixa-1.html">Abrir a Faixa 1</a><a class="btn light" href="apresentacao.html">Ver a apresentação</a></div>
</div></section>
</main>
"""
    js = """<script>
{
""" + data + r"""
const $=id=>document.getElementById(id);
let fi=0,mi=0;
{let t=0;$("lesson").innerHTML=`<div class="lbar" aria-hidden="true">${L.map(s=>`<i class="${s[3]?"hot":""}" style="flex:${s[1]} 1 0"></i>`).join("")}</div><div class="lscale" aria-hidden="true"><span>0 min</span><span>60 min</span></div><div class="lrows">`+L.map(s=>{const a=t;t+=s[1];return `<div class="lrow${s[3]?" hot":""}"><span class="t">${a}–${t} min</span><b>${s[0]}</b><p>${s[2]}</p><span class="d">${s[1]} min</span></div>`}).join("")+`</div>`;}
function render(focus){
const f=F[fi],m=f.m[mi];
$("ftabs").innerHTML=F.map((x,i)=>`<button class="ftab" role="tab" id="tab${i}" aria-selected="${i==fi}" aria-controls="xp" tabindex="${i==fi?0:-1}" data-f="${i}"><small>${x.n}</small><strong>${x.t}</strong><em>${x.c}</em><span class="st2${x.tag=="Abre já"?"":" later"}">${x.tag}</span></button>`).join("");
$("xp").setAttribute("aria-labelledby","tab"+fi);
$("flead").textContent=f.lead+".";
$("fdl").innerHTML=[["Nível",f.c],["Duração",f.dur],["Carga","96 a 192 h"],["Aulas","48 ao vivo"]].map(r=>`<dt>${r[0]}</dt><dd>${r[1]}</dd>`).join("");
$("mlist").innerHTML=f.m.map((x,i)=>`<li><button data-m="${i}" aria-current="${i==mi}"><span>${i+1}</span><b>${x[0]}</b><small>${x[1]}</small></button></li>`).join("");
$("mmeta").textContent=`${f.n} · Módulo ${mi+1} de 6 · 4 semanas`;
$("mname").textContent=m[0];
$("mlink").href=fi==0?`modulos/f1-m${mi+1}.html`:`faixas/faixa-${fi+1}.html`;$("mlink").textContent=fi==0?"Abrir o módulo →":"Ver a faixa →";
$("mcore").innerHTML=`<b>Linguagem que mais aparece:</b> ${m[2]}.`;
const lk=(i,t,s,c)=>fi==0?`<a class="a${c?" ck":""}" href="missoes/f1-m${mi+1}-a${i+1}.html">${t}<small>${s}</small></a>`:`<span class="a${c?" ck":""}">${t}<small>${s}</small></span>`;
const a=[...m[3].map((t,i)=>lk(i,t,`Aula ${i+1}`)),lk(7,m[4],"Aula 8 · checkpoint",1)];
$("weeks").innerHTML=[0,1,2,3].map(w=>`<div><h4>Semana ${w+1}</h4>${a[w*2]}${a[w*2+1]}</div>`).join("");
$("trio").innerHTML=`<div><b>Learn It · vocabulário</b><div class="chips">${V[fi][mi].map(x=>`<span>${x}</span>`).join("")}</div></div><div><b>Link It · nas aulas</b>Uma missão por aula, praticada em duplas e simulada com três saídas. A aula 8 é o checkpoint, em forma de conversa.</div><div><b>Live It · na vida real</b>Fazer de verdade: “${m[3][0].toLowerCase()}”, e contar em 1 minuto como foi na aula seguinte.</div>`;
$("xnote").textContent=fi==0?"Clique numa aula para ver o roteiro completo. Missões e vocabulário são rascunho para a equipe validar.":"Esta faixa será detalhada aula por aula depois que a Faixa 1 for validada. Missões e vocabulário são rascunho.";
const h=`f${fi+1}-m${mi+1}`;if(location.hash.startsWith("#f")&&location.hash.slice(1)!==h||location.hash==="#"+h)history.replaceState(null,"","#"+h);
if(focus==="f")$("tab"+fi).focus();if(focus==="m")$("mlist").querySelector(`[data-m="${mi}"]`).focus();
}
function fromHash(){const r=/^#f([1-4])-m([1-6])$/.exec(location.hash);if(r){fi=r[1]-1;mi=r[2]-1;return 1}}
fromHash();render();
if(/^#f[1-4]-m[1-6]$/.test(location.hash))setTimeout(()=>$("curriculo").scrollIntoView(),50);
addEventListener("hashchange",()=>{if(fromHash())render()});
$("ftabs").addEventListener("click",e=>{const b=e.target.closest("[data-f]");if(b){fi=+b.dataset.f;mi=0;render("f");history.replaceState(null,"",`#f${fi+1}-m1`)}});
$("ftabs").addEventListener("keydown",e=>{const d={ArrowRight:1,ArrowLeft:-1}[e.key];if(d){fi=(fi+d+4)%4;mi=0;render("f");e.preventDefault()}});
$("mlist").addEventListener("click",e=>{const b=e.target.closest("[data-m]");if(b){mi=+b.dataset.m;render("m");history.replaceState(null,"",`#f${fi+1}-m${mi+1}`)}});
}
</script>"""
    return f"""{head2("Currículo Escola do Imigrante", "Currículo da Escola do Imigrante, da Uptalk: método, faixas, módulos e aulas-missão.", "")}
<body>
{header2("")}
{body}
{footer2("")}
{js}
</body>
</html>
"""
