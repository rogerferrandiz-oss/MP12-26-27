#!/usr/bin/env python3
"""Genera les comandes d'una aula (un fitxer per grup) i la clau del professor.

Ús:  python3 genera_comandes.py --aula A --grups 11 --seed 2627 --sortida comandes_aula_A
Entrades (mateix directori): cataleg_A_*.csv, cataleg_B_*.csv, 26-000-Technoplay_oferta_base_materials.csv
Determinista: la mateixa aula+llavor dona sempre el mateix resultat. Una aula = una llavor diferent.

Regles d'assignació d'errades (cada grup en rep 3):
  - 3 línies de comanda diferents.
  - com a mínim 1 errada de fase 'integracio'; com a màxim 1 de 'acceptacio', 1 de 'muntatge' i 1 de gravetat 3.
Les errades surten de cataleg_B (no se n'inventa cap). Cap error és aleatori: només ho és la tria seguint les regles."""
import argparse, csv, random, re, os, collections, datetime
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

ap=argparse.ArgumentParser()
ap.add_argument("--aula",required=True); ap.add_argument("--grups",type=int,default=11)
ap.add_argument("--seed",type=int,required=True); ap.add_argument("--sortida",default=None)
ap.add_argument("--cataleg-a",default="cataleg_A_oferta_base.csv"); ap.add_argument("--cataleg-b",default="cataleg_B_oferta_base.csv")
ap.add_argument("--materials",default="26-000-Technoplay_oferta_base_materials.csv")
ap.add_argument("--defectes",type=int,default=3)
a=ap.parse_args(); out=a.sortida or f"comandes_aula_{a.aula}"; os.makedirs(out,exist_ok=True)
rng=random.Random(f"{a.seed}-{a.aula}")

def llegeix(f): return list(csv.DictReader(open(f,encoding="utf-8-sig"),delimiter=";",quotechar='"'))
A=llegeix(a.cataleg_a); B=llegeix(a.cataleg_b); M=llegeix(a.materials)
camps=collections.OrderedDict(); info={}
for r in A:
    camps.setdefault(r["id"],[]).append((r["camp"],r["valor_correcte"])); info[r["id"]]=(r["producte"],r["model"])
defs=collections.defaultdict(list)
for r in B: defs[r["id"]].append(r)
linies=[m for m in M if m["id_cataleg"] in camps]          # només productes amb catàleg
ids_lin=[m["id_cataleg"] for m in linies]
for m in linies: assert m["id_cataleg"] in defs, f"sense errades candidates: {m['id_cataleg']}"
for r in B:
    assert any(c==r["camp_afectat"] for c,_ in camps[r["id"]]), f"camp_afectat orfe: {r['codi_errada']}"

def plantilla(txt,n): 
    txt=re.sub(r"\{n-(\d+)\}",lambda m:str(n-int(m.group(1))),txt); return txt.replace("{n}",str(n))

# ---------- assignació d'errades ----------
def tria_grup():
    for _ in range(5000):
        lins=rng.sample(ids_lin,a.defectes); cand=[]
        for l in lins: cand.append(rng.choice(defs[l]))
        f=collections.Counter(c["fase_manifestacio"] for c in cand)
        if f["integracio"]>=1 and f["acceptacio"]<=1 and f["muntatge"]<=1 and sum(1 for c in cand if c["gravetat"]=="3")<=1:
            return cand
    raise SystemExit("No s'ha trobat una combinació vàlida: revisa cataleg_B")
usades=set()
def serie(pref): 
    while True:
        s=pref+"".join(rng.choice("0123456789ABCDEFGHJKLMNPQRSTUVWXYZ") for _ in range(10))
        if s not in usades: usades.add(s); return s
def lot(): return f"L{rng.choice((25,26))}{rng.randint(1,52):02d}{rng.choice('ABCDEFGHJK')}"
def datafab(): return (datetime.date(2026,1,1)+datetime.timedelta(days=rng.randint(0,230))).isoformat()
PREF={"FON":"CRS","PLB":"MSI","RAM":"CRM","CAB":"CBL","CAI":"GEN","ACC":"GEN"}

verd=PatternFill("solid",fgColor="FFFFF2CC"); gris=PatternFill("solid",fgColor="FFCCCCCC")
clau=[]; resum=[]
for g in range(1,a.grups+1):
    gid=f"{a.aula}-{g:02d}"; cands=tria_grup()
    trets={c["id"]:c for c in cands}
    wb=openpyxl.Workbook(); ws=wb.active; ws.title="Albarà"
    ws["A1"]=f"Albarà de lliurament · La Botiga del PC · comanda {gid}"; ws["A1"].font=Font(bold=True,size=13)
    ws["A2"]="Client: Aperture Holistics Consulting · Projecte 26-000-Technoplay"
    cap=["Línia","Producte","Model","Unitats comanda","Seguiment"]
    for j,h in enumerate(cap,1): c=ws.cell(4,j,h); c.fill=gris; c.font=Font(bold=True)
    for n,m in enumerate(M,5):
        for j,v in enumerate((m["id_cataleg"] or "—",m["producte"],m["model"],int(m["unitats"]),m["seguiment"]),1): ws.cell(n,j,v)
    for col,w in zip("ABCDE",(9,34,60,16,12)): ws.column_dimensions[col].width=w
    for m in linies:
        lid=m["id_cataleg"]; n=int(m["unitats"]); lotlin=m["seguiment"]=="lot"
        sh=wb.create_sheet(lid); cols=[c for c,_ in camps[lid]]
        cap=(["Lot"] if lotlin else ["Unitat","Núm. sèrie","Lot","Data fabricació"])+cols
        for j,h in enumerate(cap,1): c=sh.cell(1,j,h); c.fill=gris; c.font=Font(bold=True)
        nunits=1 if lotlin else n
        malament=rng.randrange(nunits) if lid in trets else None
        for u in range(nunits):
            vals=[(c,plantilla(v,n)) for c,v in camps[lid]]
            if u==malament:
                d=trets[lid]; vals=[(c,(plantilla(d["valor_defectuos"],n) if c==d["camp_afectat"] else v)) for c,v in vals]
                clau.append([gid,lid,info[lid][0],None,d["codi_errada"],d["familia"],d["camp_afectat"],
                             plantilla(d["valor_defectuos"],n),d["fase_manifestacio"],d["tipus_evidencia"],d["gravetat"],d["consequencia_integracio"],d["motiu_retorn"],"",f"{lid}!fila {u+2}"])
                idx_clau=len(clau)-1
            lt=lot(); sn=serie(PREF[lid[:3]])
            fila=[lt] if lotlin else [u+1,sn,lt,datafab()]
            if u==malament: clau[idx_clau][3]=("(lot) "+lt) if lotlin else sn
            for j,v in enumerate(fila+[v for _,v in vals],1): sh.cell(u+2,j,v)
        for j in range(1,len(cap)+1): sh.column_dimensions[openpyxl.utils.get_column_letter(j)].width=24
        sh.freeze_panes="A2"
    extra=[m for m in M if m["id_cataleg"] not in camps]
    if extra:
        sh=wb.create_sheet("Consumibles")
        for j,h in enumerate(["Producte","Model","Unitats","Lot","Data fabricació","Estat embalatge"],1):
            c=sh.cell(1,j,h); c.fill=gris; c.font=Font(bold=True)
        for n,m in enumerate(extra,2):
            for j,v in enumerate([m["producte"],m["model"],int(m["unitats"]),lot(),datafab(),"Precinte intacte, sense danys"],1): sh.cell(n,j,v)
        for j,w in enumerate((34,60,10,12,16,30),1): sh.column_dimensions[openpyxl.utils.get_column_letter(j)].width=w
    wb.save(f"{out}/comanda_{gid}.xlsx")
    resum.append((gid,[c["codi_errada"] for c in cands]))

# ---------- clau del professor ----------
kw=openpyxl.Workbook(); k=kw.active; k.title="Clau"
H=["Grup","Línia","Producte","Núm. sèrie / lot","Codi errada","Família","Camp","Valor defectuós","Fase","Evidència a lliurar","Gravetat","Conseqüència","Motiu de devolució","Detectat pels alumnes?","On és"]
for j,h in enumerate(H,1): c=k.cell(1,j,h); c.fill=gris; c.font=Font(bold=True)
for i,r in enumerate(clau,2):
    for j,v in enumerate(r,1): k.cell(i,j,v)
    k.cell(i,14).fill=verd
dv=DataValidation(type="list",formula1='"SÍ,NO"',allow_blank=True); k.add_data_validation(dv); dv.add(f"N2:N{len(clau)+1}")
for j,w in enumerate((8,9,30,20,12,8,18,34,12,18,9,60,50,14,14),1): k.column_dimensions[openpyxl.utils.get_column_letter(j)].width=w
k.freeze_panes="A2"; k.auto_filter.ref=f"A1:O{len(clau)+1}"
s=kw.create_sheet("Seguiment")
SH=["Grup","Errades assignades","Pendents integració","Pendents acceptació","Pendents muntatge","Pendents auditoria","Què fer"]
for j,h in enumerate(SH,1): c=s.cell(1,j,h); c.fill=gris; c.font=Font(bold=True)
for i,(gid,cod) in enumerate(resum,2):
    s.cell(i,1,gid); s.cell(i,2,", ".join(cod))
    for j,fase in ((3,"integracio"),(4,"acceptacio"),(5,"muntatge"),(6,"auditoria")):
        s.cell(i,j,f'=COUNTIFS(Clau!$A:$A,$A{i},Clau!$I:$I,"{fase}",Clau!$N:$N,"NO")').fill=verd
    s.cell(i,7,f'=IF(COUNTIFS(Clau!$A:$A,$A{i},Clau!$N:$N,"")>0,"Falta marcar SÍ/NO a la Clau",IF(C{i}>0,"Publicar paquet d\'integració",IF(D{i}>0,"Saltar a acceptació",IF(OR(E{i}>0,F{i}>0),"Només muntatge/auditoria","Cap errada: grup net"))))')
for j,w in enumerate((8,70,18,18,18,18,40),1): s.column_dimensions[openpyxl.utils.get_column_letter(j)].width=w
kw.save(f"{out}/clau_aula_{a.aula}.xlsx")
tot=collections.Counter(r[8] for r in clau)
print(f"Aula {a.aula}: {a.grups} comandes, {len(clau)} errades assignades · per fase {dict(tot)} · línies afectades {dict(collections.Counter(r[1] for r in clau))}")
