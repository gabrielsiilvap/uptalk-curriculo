"""Calendário do ano: 52 semanas, 48 de aula (12 módulos) e 4 de pausa nos feriados americanos."""
import datetime as dt
START = dt.date(2027, 1, 4)
PAUSAS = {27: "Semana do 4 de julho", 47: "Semana de Thanksgiving", 51: "Natal", 52: "Ano-novo"}
FERIADOS = {dt.date(2027,1,18): "Martin Luther King Jr. Day", dt.date(2027,2,15): "Presidents' Day", dt.date(2027,5,31): "Memorial Day",
            dt.date(2027,6,18): "Juneteenth (folga oficial)", dt.date(2027,9,6): "Labor Day", dt.date(2027,10,11): "Columbus / Indigenous Peoples' Day",
            dt.date(2027,11,11): "Veterans Day"}
MES = "jan fev mar abr mai jun jul ago set out nov dez".split()
def semanas():
    out, mod, k = [], 0, 0
    for w in range(1, 53):
        ini = START + dt.timedelta(weeks=w-1)
        if w in PAUSAS:
            out.append(dict(w=w, ini=ini, pausa=PAUSAS[w])); continue
        if k % 4 == 0: mod += 1
        k += 1
        fer = [n for d, n in FERIADOS.items() if ini <= d < ini + dt.timedelta(days=5)]
        out.append(dict(w=w, ini=ini, mod=mod, sem=(k-1) % 4 + 1, fer=fer))
    return out
def html(E):
    cells = []
    for s in semanas():
        d = f'{s["ini"].day} {MES[s["ini"].month-1]}'
        if "pausa" in s:
            cells.append(f'<li class="yw off" title="Semana {s["w"]}: pausa, {E(s["pausa"])}"><i>{s["w"]}</i><b>Pausa</b><small>{d}</small></li>')
        else:
            first = s["sem"] == 1
            fer = f'<em title="{E(", ".join(s["fer"]))}">feriado</em>' if s["fer"] else ""
            cells.append(f'<li class="yw m{(s["mod"]-1)%2}{" ms" if first else ""}" title="Semana {s["w"]}: módulo {s["mod"]}, semana {s["sem"]} de 4{(", " + E(", ".join(s["fer"]))) if s["fer"] else ""}"><i>{s["w"]}</i><b>{"M" + str(s["mod"]) if first else ""}</b><small>{d}</small>{fer}</li>')
    return '<ol class="year" aria-label="As 52 semanas de 2027">' + "".join(cells) + "</ol>"
if __name__ == "__main__":
    for s in semanas(): print(s)
