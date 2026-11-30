<!-- PERSONATGES -->
<!--
albert_formal: https://cv.copernic.cat/pluginfile.php/29324/mod_resource/content/1/Albert%20presentaci%C3%B3.png
lidia_formal:  https://cv.copernic.cat/pluginfile.php/29254/mod_resource/content/2/lidia-normal-avatar.png
-->
<!--
PENDENTS ABANS DE CONVERTIR (esborrar aquest comentari):
1. Pujar al Moodle les dues imatges d'exemple i substituir les URL «PENDENT-».
2. Verificar amb InkScape l'eina de mesura (tecla M) i que doni mm reals al plànol exportat (escala real 1:100; comprovar que no es canvia la mida del paper en desar l'SVG).
3. Confirmar que l'exemple del full (T01, C01) dona els mateixos números que aquí: 150 mm = 15 m; 264 mm; 60 mm; 34,34 m.
-->

## COM ES FAN ELS AMIDAMENTS

```destacat-info
En aquest tutorial aprendràs:
- Què és un amidament i per què va a l'oferta.
- Com és el full d'amidaments que farem servir.
- Com es fa un amidament, pas a pas, amb un exemple.
```

```bloc-dialeg
avatar: lidia_formal
nom: Lídia García
rol: Recursos Humans i Qualitat · Aperture Holistics Consulting

Un **amidament** és la llista de quantitats d'un projecte: quants metres de cable, quanta canaleta, quantes rosetes. Es treu mesurant els plànols.

Sembla un tràmit, però és la base del pressupost. Si el pressupost diu "3 bobines de cable" i no podeu explicar d'on surt el 3, no teniu un pressupost: teniu una opinió.

Per això a Aperture els amidaments van a l'oferta, ordenats i comprovables. El client pot demanar-vos com heu arribat a cada xifra, i ho heu de poder ensenyar.
```

---

### Què heu de fer

```bloc-dialeg
avatar: albert_formal
nom: Albert Serrano
rol: Mentor tècnic · Aperture Holistics Consulting

Us donem els plànols de l'edifici: tres plantes i una secció. Les obriu amb InkScape. Cada plànol porta una **escala gràfica**, com la dels mapes: una barra amb els metres que representa. Està en una capa a part, i la podeu moure i girar sobre el dibuix.

Vosaltres feu tres coses:

- Mesurar cada cable des de l'armari fins a la roseta.
- Passar les mesures al full d'amidaments.
- Portar els resultats a l'oferta i al pressupost.

No cal saber dibuixar. Només saber mesurar bé, i saber on s'ha de sumar un marge.
```

```destacat-tools
Per a aquesta activitat necessites **InkScape**. Els plànols porten una capa amb l'escala gràfica.
```

---

### Com és el full

```bloc-dialeg
avatar: albert_formal
nom: Albert Serrano
rol: Mentor tècnic · Aperture Holistics Consulting

El full té cinc pestanyes. Les cel·les blanques són per escriure; les grises són fórmules i no les toqueu.

| Pestanya | Què hi poses | Què et calcula |
|---|---|---|
| **Instruccions** | Res | Resum de com es fa servir |
| **Escala** | Quants mm fa l'escala gràfica a cada plànol i quants metres representa | Metres per mm |
| **Trams** | Una fila per cable: planta, recorregut i pujades | Longitud amb marge i si passa de 90 m |
| **Canaletes** | Una fila per tram de canaleta | Ocupació i longitud amb marge |
| **Resum** | Seccions de canaleta, fuetons i preus | Bobines, barres, rosetes i total |

Els paràmetres (marge del 10 %, reserva als extrems, bobina, barra de canaleta) són a la pestanya Escala. Els valors són els de l'exemple: si en canvieu algun, ho heu de justificar.
```

```bloc-boto
text: Fes-te una còpia del full d'amidaments
url: https://docs.google.com/spreadsheets/d/1b5FrcgbHyxv4PxehROxHgwWbbsmHy39WrUNw_Ze3dV8/edit?usp=sharing
icona: fa-table
estil: primari
```

---

### Un amidament pas a pas

```bloc-dialeg
avatar: albert_formal
nom: Albert Serrano
rol: Mentor tècnic · Aperture Holistics Consulting

Anem a amidar un sol cable: de l'armari de la planta baixa fins al primer ordinador de la zona CS2. Mireu-ho amb el dibuix al davant.
```

```bloc-passos
- **Calibra l'escala**: amb l'eina de mesura d'InkScape (tecla M), mesureu l'escala gràfica sencera, de 0 a 15 m. A la pestanya Escala, a Planta 0, escriviu els mm que heu mesurat (150) i els metres que representa (15). El full calcula els metres per mm. Feu el mateix amb la secció: 100 mm són 5 m.
- **Obre una fila**: a Trams, a T01, trieu Planta 0 i escriviu l'origen (armari) i el destí (CS2, ordinador 1).
- **Mesura el recorregut**: mesureu cada tram recte del camí real del cable, no la línia recta d'origen a destí, i sumeu-los. A l'exemple: 9,5 + 229,5 + 25 = 264 mm.
- **Mesura la pujada i la baixada**: a la secció, feu el mateix amb els trams verticals: 16 + 44 = 60 mm.
- **Escriviu-ho**: els mm horitzontals a la columna del plànol i els verticals a la de la secció. Les rosetes, a mà: un cable acaba en una roseta.
- **Comproveu el resultat**: mireu la longitud total i el "Compleix el límit?". Si diu NO, el cable passa de 90 m i cal canviar el recorregut.
```

![Planta baixa amb el cable T01: tres trams mesurats i l'escala gràfica](https://cv.copernic.cat/PENDENT-amidaments_exemple_planta0.png)

El cable surt de l'armari, va pel passadís i arriba a la fila de CS2: **264 mm** al plànol.

![Secció d'exemple amb la pujada i la baixada](https://cv.copernic.cat/PENDENT-amidaments_exemple_seccio.png)

A la secció, la pujada fa 16 mm i la baixada 44 mm: **60 mm** en total.

```destacat-ideas
Per comprovar-ho, moveu l'escala gràfica al costat del recorregut. Si el cable fa uns 26 m a l'escala, la xifra del full és correcta.
```

```bloc-dialeg
avatar: albert_formal
nom: Albert Serrano
rol: Mentor tècnic · Aperture Holistics Consulting

El full fa la resta:

| Pas | Càlcul | Resultat |
|---|---|---|
| Escala planta | 15 m / 150 mm | 0,1 m per mm |
| Horitzontal | 264 mm × 0,1 | 26,4 m |
| Vertical | 60 mm × 0,05 | 3,0 m |
| Recorregut | 26,4 + 3,0 | 29,4 m |
| Amb marge i reserva | 29,4 × 1,10 + 2 | **34,34 m** |
| Límit de 90 m | 34,34 ≤ 90 | Sí |

El marge cobreix corbes i errors de mesura. La reserva de 2 m és el sobrant per connectar a l'armari i a la roseta.

Quan tingueu tots els cables, el full suma els metres i els passa a bobines. Si els 20 cables fossin com aquest, sumarien uns 690 m. Una bobina és de 305 m: 690 / 305 = 2,26, i **s'arrodoneix amunt: 3 bobines**. No es poden comprar mitges.

Amb la canaleta és igual. Els 26,4 m del passadís, amb el marge, són 29,04 m. Barres de 2 m: 15 barres. I si hi passen 12 cables per una canaleta de 40x25, ocupen un 34 %, que és per sota del 50 % màxim.
```

```destacat-warning
No copieu els números d'aquest exemple al vostre projecte. Els plànols, les escales i els cables seran els vostres. El que heu de copiar és el procés.
```

---

### Errors que veiem cada any

```bloc-dialeg
avatar: lidia_formal
nom: Lídia García
rol: Recursos Humans i Qualitat · Aperture Holistics Consulting

Aquests errors fan que un pressupost no quadri el dia que el client el revisa.
```

```destacat-error
- Mesurar en línia recta en lloc de seguir el camí real del cable.
- Oblidar la pujada i la baixada, o comptar-les dues vegades.
- Barrejar l'escala d'un plànol amb la d'un altre.
- Comprar només una bobina quan el total en demana tres.
- Posar un preu que no surt de la llista de La Botiga del PC.
```

Si dubteu d'una mesura, torneu-la a fer. Costa dos minuts. Una mesura mal presa costa una reunió amb el client.