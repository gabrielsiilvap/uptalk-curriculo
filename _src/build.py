"""Gera o site do currículo. Rode: python3 _src/build.py (na raiz do repositório)."""
import os, base64, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from f1 import F1
from f2 import F2
from f3 import F3
from f4 import F4
ALL = {1: F1, 2: F2, 3: F3, 4: F4}
FN = 1
E = html.escape
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get("SITE_OUT", ROOT)
V2 = OUT != ROOT
CUR = {}

FAIXAS = [
 dict(n=1,t="Primeiros passos",c="do zero ao A1",dur="6 a 7 meses",abre="Abre já",lead="O aluno se apresenta, se vira na cidade, faz compras, come fora e resolve o básico de saúde.",
  cando=["Se apresentar e dar dados pessoais: nome, endereço, telefone","Entender e usar frases do dia a dia sobre necessidades imediatas","Pedir e entender direções, preços e horários","Pedir ajuda numa emergência e entender instruções simples"]),
 dict(n=2,t="Dia a dia",c="do A1 ao A2",dur="6 a 7 meses",abre="Abre já",lead="O aluno resolve a vida: trabalho, médico, escola dos filhos, moradia e serviços.",
  cando=["Conversar sobre trabalho, família e rotina","Resolver situações em consultórios, bancos e escolas","Contar o que aconteceu no passado","Lidar com atendimento ao cliente"],
  mods=[("Trabalho","Sua função, ordens do chefe, folga e pagamento"),("Médico","Sintomas, receita, pediatra"),("Escola dos filhos","Reunião de pais, recados e faltas"),("Moradia","Aluguel, contas e reparos"),("Serviços","Banco, celular e atendimento ao cliente"),("Comunidade","Vizinhos, convites e eventos locais")]),
 dict(n=3,t="Autonomia I",c="do A2 ao B1 inicial",dur="6 a 8 meses",abre="Abre conforme a demanda",lead="O aluno cresce no trabalho e resolve problemas por conta própria.",
  cando=["Fazer uma entrevista de emprego","Resolver problemas por telefone","Contar a própria história","Entender notícias e avisos locais"],
  mods=[("Buscar emprego","Vagas, aplicação e entrevista"),("No trabalho","Reuniões, segurança e feedback"),("Resolver por telefone","Cobranças e atendimento automático"),("Carro e trânsito","DMV, oficina e seguro"),("Minha história","Experiências e a história de imigração"),("Notícias locais","Avisos, clima e eventos da cidade")]),
 dict(n=4,t="Autonomia II",c="B1",dur="6 a 8 meses",abre="Abre conforme a demanda",lead="O aluno defende os próprios interesses: carreira, contratos, saúde e opinião.",
  cando=["Negociar no trabalho e escrever e-mails profissionais","Entender contratos e pedir esclarecimentos","Dar opinião e debater com educação","Apresentar um tema por 3 a 5 minutos"],
  mods=[("Crescer na carreira","Promoção, negociação e e-mail profissional"),("Documentos e contratos","Entender e pedir esclarecimentos"),("Saúde e seguro","Planos de saúde e contas de hospital"),("Estudar nos EUA","Cursos e community college"),("Opinião e cultura","Debater e lidar com diferenças culturais"),("Falar em público","Apresentar de 3 a 5 min, reunião de pais")]),
]
for _f in FAIXAS: _f["mods"] = [(m["nome"], m["sub"]) for m in ALL[_f["n"]]]

def page(title, depth, body, desc):
    up = "../" * depth
    if V2: return page2(title, depth, body, desc)
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Archivo:wght@500;600;700;800&family=Inter:wght@400;500;600&family=Yellowtail&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/site.css?v=4">
</head>
<body>
<header><div class="wrap">
<a href="{up}index.html"><img class="logo" src="{up}assets/logo.png" alt="Uptalk"></a>
<nav><a href="{up}index.html">Visão geral</a><a href="{up}apresentacao.html">Apresentação</a>{''.join(f'<a href="{up}faixas/faixa-{f["n"]}.html">Faixa {f["n"]}</a>' for f in FAIXAS)}</nav>
</div></header>
{body}
<footer><div class="wrap"><img src="{up}assets/logo.png" alt="Uptalk"><span>Uptalk · Escola do Imigrante · proposta de currículo em construção</span></div></footer>
</body>
</html>
"""

AC = ' aria-current="page"'
NAV2 = [("Método","index.html#metodo"),("Currículo","index.html#curriculo"),("A semana","index.html#semana"),("O ano","index.html#ano"),("O aluno","index.html#aluno"),("As faixas","faixas/faixa-1.html"),("Aulas","aulas/index.html")]
FONT2 = '<link href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@600;700;800;900&family=Libre+Franklin:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Mr+Dafoe&display=swap" rel="stylesheet">'
def head2(title, desc, up):
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{FONT2}
<link rel="stylesheet" href="{up}assets/site.css?v=5"><link rel="stylesheet" href="{up}assets/v2-base.css?v=1"><link rel="stylesheet" href="{up}assets/p-chrome.css?v=2"><link rel="stylesheet" href="{up}assets/p-content.css?v=2"><link rel="stylesheet" href="{up}assets/v2.css?v=1"><link rel="stylesheet" href="{up}assets/v3.css?v=1">
</head>"""
def header2(up, here=""):
    links = "".join(f'<a href="{up}{h}"{AC if h==here else ""}>{t}</a>' for t, h in NAV2)
    return f'<header><div class="wrap"><a href="{up}index.html" aria-label="Uptalk, início"><img class="logo" src="{up}assets/logo.png" alt="Uptalk"></a><nav aria-label="Principal">{links}<a class="cta" href="{up}apresentacao.html">Apresentação</a></nav></div></header>'
def footer2(up):
    return f'<footer><div class="wrap"><img src="{up}assets/logo.png" alt="Uptalk"><span>Uptalk · Escola do Imigrante · proposta de currículo em construção</span></div></footer>'
def side2(up):
    fn = CUR.get("f")
    if fn not in ALL: return ""
    fx = FAIXAS[fn-1]
    tabs = "".join(f'<a href="{up}faixas/faixa-{k}.html"{AC if k==fn else ""}>{k}</a>' for k in ALL)
    items = []
    for i, m in enumerate(ALL[fn]):
        on = CUR.get("m") == i
        sub = ""
        if on:
            aulas = [x[0] for x in m["missoes"]] + ["Checkpoint"]
            sub = "<ol>" + "".join(f'<li><a href="{up}missoes/{mid(i,k)}.html"{AC if CUR.get("a")==k else ""}>{k+1}. {E(t)}</a></li>' for k, t in enumerate(aulas)) + "</ol>"
        items.append(f'<li class="{"on" if on else ""}"><a href="{up}modulos/f{fn}-m{i+1}.html"{AC if on and "a" not in CUR else ""}><span>{i+1}</span>{E(m["nome"])}</a>{sub}</li>')
    return f'<aside class="side" aria-label="Módulos da Faixa {fn}"><nav class="ftabs2" aria-label="Faixas">{tabs}</nav><a class="sh" href="{up}faixas/faixa-{fn}.html">Faixa {fn} · {E(fx["t"])}</a><ol>{"".join(items)}</ol></aside>'
import re as _re
def enhance(body):
    # ids nas seções e índice "nesta página" para as aulas
    ids = []
    def sid(m):
        t = _re.sub(r"<[^>]+>", "", m.group(2)); k = _re.sub(r"[^a-z0-9]+", "-", t.lower().split(" · ")[0].encode("ascii","ignore").decode()).strip("-")
        ids.append((k, t.split(" · ")[0])); return f'<section id="{k}">{m.group(1)}<h2>{m.group(2)}</h2>'
    body = _re.sub(r'<section>(<div class="wrap">(?:<div class="grid g2">)?)\s*<h2>(.*?)</h2>', sid, body)
    if '<div class="card navy"><span class="tag">Live It' in body:
        body = body.replace('<section><div class="wrap"><div class="grid g2">\n<div class="card navy"><span class="tag">Live It', '<section id="live-it"><div class="wrap"><div class="grid g2">\n<div class="card navy"><span class="tag">Live It', 1); ids.append(("live-it", "Live It"))
    if "a" in CUR and ids:
        a = CUR["a"]
        prog = '<div class="prog" aria-label="Aula ' + str(a+1) + ' de 8">' + "".join(f'<i class="{"c" if k==a else ("d" if k<a else "")}"></i>' for k in range(8)) + '</div>'
        otp = '<nav class="otp" aria-label="Nesta página"><b>Nesta página</b>' + "".join(f'<a href="#{k}">{E(t)}</a>' for k, t in ids) + '</nav>'
        body = body.replace('<span class="pill">', prog + '<span class="pill">', 1)
        body = body.replace('</div></div>\n<section', otp + '</div></div>\n<section', 1)
    return body
def page2(title, depth, body, desc):
    up = "../" * depth
    side = side2(up); body = enhance(body)
    here = "faixas/faixa-1.html" if CUR.get("f") in ALL else ""
    main = f'<div class="layout">{side}<main>{body}</main></div>' if side else f"<main>{body}</main>"
    return f"""{head2(title, desc, up)}
<body>
{header2(up, here)}
{main}
{footer2(up)}
</body>
</html>
"""

def write(rel, s):
    p = os.path.join(OUT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(s)

def mid(m, a): return f"f{FN}-m{m+1}-a{a+1}"
REF = {(4,0):['At Chick-fil-A','Ordering Coffee at a Coffee Shop'],(2,1):['At the Airport (parte das direções no aeroporto)']}
CLIMA = {1:"Na Faixa 1, o relato pode começar em português, e a fala em inglês cresce à medida que a compreensão cresce.",2:"Na Faixa 2, o relato já é em inglês, com frases curtas; o português fica para tirar uma dúvida rápida.",3:"Na Faixa 3, a aula é toda em inglês. O professor reformula e dá tempo, e o aluno conta histórias mais longas.",4:"Na Faixa 4, a aula é toda em inglês e o foco é precisão e segurança: o aluno argumenta, negocia e apresenta."}
HIST = {1:"a Ana, recém-chegada aos EUA, precisa",2:"a Ana, que já se vira no dia a dia, precisa",3:"a Ana, que mora nos EUA há alguns anos, precisa",4:"a Ana, que já trabalha e estuda em inglês, precisa"}
RASCUNHO = '<p class="note">Rascunho para a equipe pedagógica validar. Os vídeos de input partem do acervo do curso online IDE e ainda precisam ser mapeados.</p>'

# ---------- Faixas ----------
for f in FAIXAS:
    n = f["n"]; det = True; FN = n
    cards = []
    for i, (nm, sb) in enumerate(f["mods"]):
        inner = f'<span class="tag">Módulo {i+1} · 4 semanas</span><h3>{E(nm)}</h3><p class="m">{E(sb)}</p>'
        cards.append(f'<a class="card" href="../modulos/f{n}-m{i+1}.html">{inner}<p class="m" style="margin-top:10px"><b>7 missões e 1 checkpoint →</b></p></a>' if det else f'<div class="card">{inner}</div>')
    body = f"""<div class="hero"><div class="wrap">
<div class="crumb"><a href="../index.html">Visão geral</a><span>›</span><span>Faixa {n}</span></div>
<span class="pill">Faixa {n} · {E(f['abre'])}</span>
<h1>{E(f['t'])}: {E(f['c'])}</h1>
<p class="lead">{E(f['lead'])}</p>
<div class="chips"><span>{E(f['c'])}</span><span>{E(f['dur'])}</span><span>6 módulos de 4 semanas</span><span>48 aulas ao vivo</span><span>96 a 192 h, conforme o pacote</span></div>
</div></div>
<section><div class="wrap">
<h2>Módulos</h2><p class="sub">Os módulos podem vir em qualquer ordem: as turmas giram, e o aluno novo entra no início de qualquer módulo.{'' if det else ' O detalhamento desta faixa vem depois que a Faixa 1 for validada.'}</p>
<div class="grid g3">{''.join(cards)}</div>
</div></section>
<section><div class="wrap"><div class="grid g2">
<div class="card navy"><h3>Ao fim da faixa, o aluno consegue</h3><ul class="l">{''.join(f'<li>{E(x)}</li>' for x in f['cando'])}</ul></div>
<div class="card"><h3>Checkpoint de faixa</h3><p class="m">Depois dos seis módulos, o aluno faz o checkpoint de faixa: uma conversa simulada que junta situações de vários módulos. Quem passa recebe o certificado e segue para a próxima faixa. Quem não passa faz mais um módulo na mesma faixa, com tema novo, mais Learn It e clínica.</p></div>
</div></div></section>"""
    CUR.clear(); CUR.update(f=n)
    write(f"faixas/faixa-{n}.html", page(f"Faixa {n}: {f['t']}", 1, body, f"Faixa {n} do currículo da Escola do Imigrante: {f['t']}, {f['c']}."))

# ---------- Módulos e missões de todas as faixas ----------
for FN, FM in ALL.items():
  for mi, m in enumerate(FM):
     aulas = [(i, x[0]) for i, x in enumerate(m["missoes"])] + [(7, "Checkpoint: " + m["checkpoint"][0])]
     weeks = []
     for w in range(4):
         links = "".join(f'<a href="../missoes/{mid(mi,i)}.html">{E(t)}<small>Aula {i+1}{" · checkpoint" if i==7 else ""}</small></a>' for i, t in aulas[w*2:w*2+2])
         voc = []
         for i, _ in aulas[w*2:w*2+2]:
             if i < 7: voc += m["missoes"][i][3]
         vtxt = f'<p class="m" style="margin-top:10px"><b>Palavras que mais aparecem na semana</b></p><div class="voc">{"".join(f"<span>{E(v)}</span>" for v in voc)}</div>' if voc else '<p class="m" style="margin-top:10px">Semana de revisão: o checkpoint usa o vocabulário do módulo inteiro.</p>'
         weeks.append(f'<div class="card"><h3>Semana {w+1}</h3>{links}{vtxt}</div>')
     body = f"""<div class="hero"><div class="wrap">
 <div class="crumb"><a href="../index.html">Visão geral</a><span>›</span><a href="../faixas/faixa-{FN}.html">Faixa {FN}</a><span>›</span><span>{E(m['nome'])}</span></div>
 <span class="pill">Faixa {FN} · Módulo {mi+1}</span>
 <h1>{E(m['nome'])}</h1>
 <p class="lead">{E(m['sub'])}. Quatro semanas, duas aulas por semana. Cada aula é uma missão completa; todas usam o mesmo núcleo de linguagem.</p>
 </div></div>
 <section><div class="wrap"><div class="grid g2">
 <div class="card navy"><h3>Linguagem que mais aparece</h3><p class="m">Estas formas aparecem em todas as histórias e aulas do módulo, cada vez numa situação diferente. Não é aula de gramática: o aluno ouve muitas vezes e adquire no seu tempo; ninguém é cobrado pela regra.</p><ul class="l">{''.join(f'<li>{E(x)}</li>' for x in m['nucleo'])}</ul></div>
 <div class="card yel"><h3>Checkpoint: {E(m['checkpoint'][0])}</h3><p class="m">{E(m['checkpoint'][1])}</p><p style="margin-top:10px"><a href="../missoes/{mid(mi,7)}.html"><b>Ver os critérios →</b></a></p></div>
 </div></div></section>
 <section><div class="wrap">
 <h2>Semana a semana</h2><p class="sub">Clique numa aula para ver o Learn It, o roteiro do Link It e a missão Live It.</p>
 <div class="wk">{''.join(weeks)}</div>
 <p class="note">A lista completa da semana terá de 30 a 40 itens, somando as palavras das missões, as frases-chave e o núcleo. Aqui estão as palavras centrais de cada missão.</p>
 </div></section>
 <section><div class="wrap">
 <h2>Materiais deste módulo</h2><p class="sub">Na ordem de produção, do mais barato ao mais caro.</p>
 <div class="grid g4">
 <div class="card"><span class="tag">1</span><h3>Histórias e áudios</h3><p class="m">Uma história curta por missão, com imagens e áudio com transcrição. Flashcards de apoio, para reconhecer.</p></div>
 <div class="card"><span class="tag">2</span><h3>Roteiro das aulas</h3><p class="m">Plano do Link It de cada missão, Live It e rubrica do checkpoint.</p></div>
 <div class="card"><span class="tag">3</span><h3>Exercícios</h3><p class="m">Curtos e com correção automática, para fazer em casa.</p></div>
 <div class="card"><span class="tag">4</span><h3>Vídeos de input</h3><p class="m">Base: vídeos do IDE gravados pela Giulia. Gravar só as lacunas.</p></div>
 </div>{RASCUNHO}
 </div></section>"""
     CUR.clear(); CUR.update(f=FN, m=mi)
     write(f"modulos/f{FN}-m{mi+1}.html", page(f"{m['nome']} · Faixa {FN}", 1, body, f"Módulo {m['nome']} da Faixa {FN}: núcleo, semanas, vocabulário e checkpoint."))

     for ai in range(8):
         CUR.clear(); CUR.update(f=FN, m=mi, a=ai)
         prev = f'<a href="{mid(mi,ai-1)}.html"><small>← Aula {ai}</small>{E(aulas[ai-1][1])}</a>' if ai > 0 else f'<a href="../modulos/f{FN}-m{mi+1}.html"><small>← Módulo</small>{E(m["nome"])}</a>'
         nxt = f'<a href="{mid(mi,ai+1)}.html" style="text-align:right"><small>Aula {ai+2} →</small>{E(aulas[ai+1][1])}</a>' if ai < 7 else f'<a href="../modulos/f{FN}-m{mi+1}.html" style="text-align:right"><small>Módulo →</small>{E(m["nome"])}</a>'
         crumb = f'<div class="crumb"><a href="../index.html">Visão geral</a><span>›</span><a href="../faixas/faixa-{FN}.html">Faixa {FN}</a><span>›</span><a href="../modulos/f{FN}-m{mi+1}.html">{E(m["nome"])}</a><span>›</span><span>Aula {ai+1}</span></div>'
         if ai < 7:
             t, obj, fr, voc, des, live = m["missoes"][ai]
             relato = "Cada aluno conta em 1 minuto como foi a missão Live It da aula anterior." if ai > 0 else "Primeira aula do módulo: cada aluno conta em 1 minuto como foi a última missão Live It, mesmo que de outro módulo."
             body = f"""<div class="hero"><div class="wrap">{crumb}
 <span class="pill">Aula {ai+1} de 8 · Semana {ai//2+1}</span>
 <h1>{E(t)}</h1>
 <p class="lead">Hoje eu consigo {E(obj)}.</p>
 <div class="chips y"><span>60 min ao vivo</span><span>Learn It em casa</span><span>Live It na vida real</span></div>
 </div></div>
 <section><div class="wrap">
 <h2>Learn It · antes da aula</h2><p class="sub">Feito em casa, com foco em entender, não em decorar. Não precisa entender cada palavra. Quem não conseguiu ouve a história nos 10 primeiros minutos da aula.</p>
 <div class="grid g3">
 <div class="card yel"><h3>Frases-chave</h3><ul class="phr">{''.join(f'<li>{E(x)}</li>' for x in fr)}</ul></div>
 <div class="card"><h3>Palavras que vão aparecer</h3><div class="voc">{''.join(f'<span>{E(v)}</span>' for v in voc)}</div><p class="m" style="margin-top:12px">Para reconhecer quando ouvir. Viram flashcards de apoio, com imagem e áudio; o aluno não é testado na lista.</p></div>
 <div class="card"><h3>História e escuta</h3><p class="m"><b>História em vídeo:</b> {HIST[FN]} {E(obj)}. Contada devagar, com imagens e gestos, usando as frases-chave. Base: acervo do IDE.</p><p class="m" style="margin-top:10px"><b>Tarefa:</b> ouvir a história duas vezes; na segunda, completar as lacunas da transcrição enquanto ouve.</p></div>
 </div>
 </div></section>
 <section><div class="wrap">
 <h2>Link It · roteiro da aula</h2><p class="sub">A aula começa ouvindo e termina usando. 35 dos 60 minutos são o grupo praticando, e ninguém é forçado a falar antes de estar pronto.</p>
 <div class="tl">
 <div><span><b>Learn It relâmpago</b><i>10 min</i></span><p>Hora da história: o professor conta a história da missão com imagens, gestos e fala lenta, usando as frases-chave. A turma só ouve e reage. Quem não preparou alcança a turma aqui.</p></div>
 <div><span><b>Relato do Live It</b><i>5 min</i></span><p>{E(relato)}</p></div>
 <div><span><b>Missão do dia</b><i>5 min</i></span><p>O professor apresenta a situação e o objetivo: “hoje eu consigo {E(obj)}”.</p></div>
 <div class="hot"><span><b>Prática guiada</b><i>15 min</i></span><p>Primeiro, perguntas sobre a história (estilo TPRS): sim ou não, uma coisa ou outra, depois perguntas abertas; vale responder com gesto, uma palavra ou uma frase. Depois, duplas com as frases-chave. O professor não interrompe para corrigir: repete a frase do aluno do jeito certo e segue a conversa.</p></div>
 <div class="hot"><span><b>Simulação</b><i>20 min</i></span><p>Role-play da situação real: {E(t.lower())}. O professor escolhe a saída de cada aluno.</p>
 <div class="exits"><div><b>Básico</b><br>Entende a situação e cumpre a missão com palavras soltas, gestos ou frases prontas.</div><div><b>Esperado</b><br>Adapta as frases à própria vida: o próprio nome, endereço, família.</div><div><b>Desafio</b><br>{E(des)}</div></div></div>
 <div><span><b>Fechamento</b><i>5 min</i></span><p>Frase mais útil do dia, combinação da missão Live It e registro: presença e missão cumprida (sim, parcial ou não).</p></div>
 </div>
 <p class="note">Clima da aula: sem pressão e sem exposição. {CLIMA[FN]}</p>
 <div>
 </div>
 </div></section>
 <section><div class="wrap">
 <h2>Telas da aula</h2><p class="sub">No formato visual que a Uptalk já usa: uma foto real por tela, a frase que o aluno vai ouvir e a resposta, montando a situação passo a passo.</p>
 <div class="grid g4">
 <div class="card yel"><span class="tag">Tela 1</span><h3>A situação</h3><p class="m">Foto do lugar e o objetivo: “hoje eu consigo {E(obj)}”.</p></div>
 {''.join(f'<div class="card"><span class="tag">Tela {k+2}</span><h3>{E(x)}</h3><p class="m">Foto da cena, a fala de quem está do outro lado e opções de resposta com imagem.</p></div>' for k,x in enumerate(fr))}
 <div class="card"><span class="tag">Tela {len(fr)+2}</span><h3>Monte a sua frase</h3><p class="m">Quadro de troca: o aluno escolhe as peças e monta a frase com a própria informação.</p></div>
 <div class="card navy"><span class="tag">Tela {len(fr)+3}</span><h3>Sua vez</h3><p class="m">A situação inteira, do começo ao fim, para a simulação.</p></div>
 </div>
 {('<p class="note"><b>Aulas existentes para adaptar:</b> ' + E('; '.join(REF[(mi,ai)])) + '. Já seguem esse formato: aproveitar as telas e encaixar no roteiro de Learn It, Link It e Live It.</p>') if FN == 1 and (mi,ai) in REF else ''}
 </div></section>
 <section><div class="wrap"><div class="grid g2">
 <div class="card navy"><span class="tag">Live It · depois da aula</span><h3>{E(live)}</h3><p class="m" style="margin-top:8px"><b>Se ainda não se sente pronto para falar:</b> observe essa situação acontecendo em inglês (numa loja, no trabalho, num vídeo) e anote 3 frases que ouviu.</p><p class="m" style="margin-top:8px">Relato de 1 minuto no começo da aula seguinte. O que não deu certo vira prática na clínica semanal.</p></div>
 <div class="card"><span class="tag">Linguagem que mais aparece no módulo</span><h3>{E(m['nome'])}</h3><ul class="l m">{''.join(f'<li>{E(x)}</li>' for x in m['nucleo'])}</ul></div>
 </div>{RASCUNHO}</div></section>
 <section><div class="wrap"><div class="pn">{prev}{nxt}</div></div></section>"""
             write(f"missoes/{mid(mi,ai)}.html", page(f"{t} · {m['nome']}", 1, body, f"Aula-missão {t}, módulo {m['nome']}, Faixa {FN}."))
         else:
             ct, sit, crit = m["checkpoint"]
             crit = ["Entende as perguntas e reage, com palavras, frases ou gestos"] + list(crit)
             rows = "".join(f"<tr><td>{E(c)}</td><td>Faz sozinho, mesmo com pequenos erros</td><td>Faz com ajuda do professor</td><td>Não consegue</td></tr>" for c in crit)
             allvoc = sorted({v for x in m["missoes"] for v in x[3]}, key=str.lower)
             body = f"""<div class="hero"><div class="wrap">{crumb}
 <span class="pill">Aula 8 de 8 · Checkpoint do módulo</span>
 <h1>{E(ct)}</h1>
 <p class="lead">{E(sit)}</p>
 <div class="chips y"><span>60 min ao vivo</span><span>Tom de conversa, não de prova</span><span>Entender conta tanto quanto falar</span></div>
 </div></div>
 <section><div class="wrap">
 <h2>Como funciona</h2><p class="sub">Uma situação que junta as missões do módulo. Cada aluno passa pela simulação, sozinho ou em dupla, enquanto os outros observam e depois trocam.</p>
 <div class="tl">
 <div><span><b>Aquecimento</b><i>10 min</i></span><p>Uma história nova que junta as situações do módulo, contada pelo professor. Ajuda a turma a relaxar antes da conversa.</p></div>
 <div class="hot"><span><b>Simulações</b><i>40 min</i></span><p>Cada aluno faz a situação completa com o professor no outro papel, como uma conversa. O professor ajuda quando o aluno trava e marca a rubrica sem interromper.</p></div>
 <div><span><b>Devolutiva</b><i>10 min</i></span><p>Cada aluno ouve o que fez bem e o que treinar. A coordenação recebe o resultado no mesmo dia.</p></div>
 </div>
 </div></section>
 <section><div class="wrap">
 <h2>Rubrica</h2><p class="sub">Proposta: o aluno cumpre o módulo com a compreensão em “cumpriu” e pelo menos 3 dos outros 5 critérios em “cumpriu”. Erros de gramática que não atrapalham a mensagem não contam. Nota máxima em 2 checkpoints seguidos permite acelerar.</p>
 <div style="overflow-x:auto"><table><tr><th>Critério</th><th>Cumpriu</th><th>Parcial</th><th>Não cumpriu</th></tr>{rows}</table></div>
 </div></section>
 <section><div class="wrap"><div class="grid g2">
 <div class="card"><h3>Palavras que aparecem na conversa</h3><div class="voc">{''.join(f'<span>{E(v)}</span>' for v in allvoc)}</div></div>
 <div class="card navy"><h3>Depois do checkpoint</h3><ul class="l"><li><b>Cumpriu:</b> segue o ciclo para o próximo módulo.</li><li><b>Não cumpriu:</b> segue com a turma, com Learn It de reforço e clínica semanal nos critérios que faltaram.</li><li><b>Nota máxima em 2 seguidos:</b> pode antecipar o checkpoint de faixa.</li></ul></div>
 </div>{RASCUNHO}</div></section>
 <section><div class="wrap"><div class="pn">{prev}{nxt}</div></div></section>"""
             write(f"missoes/{mid(mi,ai)}.html", page(f"Checkpoint · {m['nome']}", 1, body, f"Checkpoint do módulo {m['nome']}, Faixa {FN}: situação e rubrica."))

# ---------- Página inicial ----------
logo = base64.b64encode(open(os.path.join(ROOT, "assets/logo.png"), "rb").read()).decode()
if not V2:
    write("index.html", open(os.path.join(ROOT, "_src/index.tpl.html")).read().replace("LOGO", logo))
else:
    from v2 import index2
    write("index.html", index2(open(os.path.join(ROOT, "_src/index.tpl.html")).read()))
# ---------- Aulas (material de aula) ----------
CUR = {}
AUL = [("t1-m1/index.html","Track 1 · Módulo 1","Quem sou eu: as 8 aulas completas","Cada aula com vocabulário, história, o bloco de gramática com pronúncia, prática com gabarito, role-play A/B, bilhete de saída e tarefa de casa. É o piloto do formato."),
       ("t1-m1-a1/index.html","Track 1 · Módulo 1 · Aula 1","Slides da Aula 1: Hi, I'm Ana","Os 23 slides para o teacher projetar no Zoom. Setas ou clique para avançar, N mostra as notas do teacher, F põe em tela cheia."),
       ("cobertura/index.html","Tracks 1 e 2 · A1 e A2","As 84 aulas e o que cada uma cobre","Bloco, gramática e can-do de cada aula, as 1.792 palavras da lista A1–A2 distribuídas aula por aula, e o checklist do CEFR conferido item por item.")]
cards = "".join(f'<a class="card" href="{h}"><span class="tag">{E(t)}</span><h3>{E(n)}</h3><p class="m">{E(d)}</p><p class="m" style="margin-top:10px"><b>Abrir →</b></p></a>' for h,t,n,d in AUL)
body = f"""<div class="hero"><div class="wrap">
<div class="crumb"><a href="../index.html">Visão geral</a><span>›</span><span>Aulas</span></div>
<span class="pill">Material de aula · em produção</span>
<h1>As aulas</h1>
<p class="lead">O material das aulas, começando pelo Track 1. A sequência de toda aula: palavras, história, o bloco, prática, produção e bilhete de saída.</p>
<div class="chips"><span>84 aulas mapeadas (A1 e A2)</span><span>1.792 palavras</span><span>Módulo 1 pronto como piloto</span></div>
</div></div>
<section><div class="wrap"><div class="grid g3">{cards}</div>
<p class="note">Rascunho para a equipe pedagógica validar. Os outros módulos seguem o formato do Módulo 1 depois da validação.</p>
</div></section>"""
write("aulas/index.html", page("Aulas · Escola do Imigrante", 1, body, "Material das aulas da Escola do Imigrante: aulas completas, slides e cobertura do vocabulário A1–A2."))
print("ok")
