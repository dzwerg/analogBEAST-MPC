"""python3 learn.py [--prepare] from the MPC checkout. Requires Pillow and DejaVu Sans."""
from pathlib import Path
import json, shutil, subprocess, sys, os
from PIL import Image,ImageFont,ImageDraw
root=Path(__file__).resolve().parent
os.chdir(root)
dest=root/'build'/'learn'
dest.mkdir(parents=True,exist_ok=True)
for path in ('src','assets','web','presets'):
    shutil.copytree(path,dest/path,dirs_exist_ok=True)
for p in root.iterdir():
    if p.is_file() and p.suffix in ('.js','.json','.sh','.md','.txt'): shutil.copy2(p,dest)
os.chdir(dest)
def write(path,s):
    Path(path).write_text(s,encoding='utf8',newline='\n')
lessons="""8 0|Ein Sägezahn|Halte ein Pad. Du hörst einen hellen, gleichmäßigen Ton.|Ein Oszillator wiederholt eine Schwingung. Die steile Kante erzeugt viele Obertöne.
5 34|Ein zweiter Oszillator|Halte den Ton. Die Lautstärke pulsiert langsam.|OSC 2 ist leicht höher gestimmt. Die Wellen verstärken und schwächen sich abwechselnd.
12 26|Feinstimmung|Das Pulsieren wird schneller.|Der größere Frequenzabstand beschleunigt die Schwebung.
7 7|Quinte|Du hörst jetzt zwei Tonhöhen auf einem Pad.|Sieben Halbtöne Abstand ergeben ungefähr das Frequenzverhältnis 3 zu 2.
10 2|Hard Sync|Die obere Stimme bekommt eine andere Klangfarbe.|Jeder neue Zyklus von OSC 1 startet OSC 2 neu. Die verkürzten Wellen liefern neue Teiltöne.
10 3|Ringmodulation|Die obere Stimme klingt metallischer.|Die Multiplikation der Wellen erzeugt Summen und Differenzen ihrer Frequenzen.
10 0|Freie Oszillatoren|Du hörst wieder die Quinte.|Im freien Modus werden beide Wellen unabhängig erzeugt und gemischt.
7 12|Oktave|Die beiden Töne verschmelzen stärker.|Bei zwölf Halbtönen schwingt OSC 2 fast doppelt so schnell wie OSC 1.
12 0|Reine Oktave|Achte auf die ruhigere obere Stimme.|Ohne Feinverstimmung trifft OSC 2 genau den zweiten Teilton von OSC 1.
9 1|Rechteck oben|Der obere Ton klingt hohler.|Ein symmetrisches Rechteck enthält nur ungerade Vielfache seines Grundtons.
9 2|Dreieck oben|Die obere Stimme wirkt weicher.|Beim Dreieck fallen die hohen Teiltöne schneller im Pegel ab.
4 0|OSC 2 allein|Der tiefe Ton verschwindet. Spiele dieselbe Taste erneut.|Der Mixer nimmt nur den ersten Oszillator heraus. Die Oktavlage von OSC 2 bleibt.
4 55|Mischverhältnis|Die tiefe Stimme trägt den Klang wieder.|Mehr Pegel für OSC 1 gibt seinem Grundton und seinen Obertönen mehr Gewicht.
8 3|Sinus|Hör auf die tiefe Stimme. Ihr Summen wird weich.|Ein idealer Sinus hat nur eine Frequenz. Die obere Stimme bleibt hörbar.
8 2|Dreieck|Der tiefe Ton gewinnt etwas Kontur.|Die Ecken der Welle fügen dem Grundton schwache ungerade Obertöne hinzu.
8 1|Puls|Die tiefe Stimme klingt jetzt deutlich kantiger.|Die abrupten Pegelsprünge liefern kräftigere hohe Teiltöne.
2 62|Pulsbreite|Der Klang wird dünner und nasaler.|Die beiden Teile der Periode dauern verschieden lang. Gerade Obertöne kommen hinzu.
8 4|Supersaw|Ein einzelner Tastendruck klingt wie mehrere Stimmen.|Mehrere leicht verstimmte Sägezähne überlagern sich.
2 14|Breite der Supersaw|Das Klangbild wird ruhiger.|Shape steuert hier die Spreizung der Sägezähne. Kleine Abstände schlagen langsamer.
8 0|Zurück zum Sägezahn|Der schwebende Chor verschwindet.|OSC 1 erzeugt wieder eine einzelne Sägezahnwelle.
23 36|Suboszillator|Spiele in mittlerer Lage. Unter dem Ton erscheint Bass.|Der Sub schwingt mit der halben Grundfrequenz.
24 2|Zweite Suboktave|Der Bass rutscht noch eine Oktave tiefer.|Ein Viertel der Grundfrequenz braucht viermal so lange für eine Schwingung.
25 40|Oberton beimischen|Am oberen Rand wird der Klang kräftiger.|Eine zusätzliche Schwingung verstärkt das Doppelte der Grundfrequenz.
26 3|Dritter Teilton|Der Zusatzton steht jetzt eine Quinte über der Oktave.|Der Generator multipliziert die Grundfrequenz mit drei.
6 13|Rauschen|Hör auf das Zischen hinter dem Ton.|Zufällige Pegeländerungen verteilen Energie über viele Frequenzen.
3 28|Wavefolding|Der Ton bekommt eine raue Kante.|Der Wavefolder klappt Spitzen zurück. Die neuen Knicke erzeugen weitere Teiltöne.
0 64|Tiefpass|Der Klang wird dunkler. Auch das Zischen lässt nach.|Der Tiefpass dämpft Frequenzen oberhalb seiner Grenzfrequenz.
1 48|Resonanz|Ein schmaler Bereich tritt pfeifend hervor.|Rückkopplung betont die Umgebung der Grenzfrequenz.
0 89|Filterfahrt|Der betonte Bereich wandert nach oben.|Mit der Grenzfrequenz verschiebt sich auch die Resonanzspitze.
13 1|Flacher Tiefpass|Mehr Höhen dringen durch.|Zwölf Dezibel pro Oktave dämpfen oberhalb der Grenze sanfter als vierundzwanzig.
13 2|Bandpass|Der Klang wirkt kleiner und mittiger.|Nur ein Bereich um die Mittenfrequenz bleibt deutlich hörbar.
13 3|Hochpass|Der Bass verschwindet fast ganz.|Der Hochpass lässt die oberen Anteile durch und schwächt tiefe Frequenzen.
13 4|MS20|Achte auf den Charakter der Resonanz.|Das andere Filtermodell verarbeitet die Rückkopplung anders als der Hochpass.
13 5|Steiner Tiefpass|Der Grundton wird wieder tragender.|Das Steiner-Modell arbeitet hier als Tiefpass und lässt tiefe Anteile passieren.
22 23|Brute|Der Ton bekommt mehr Biss.|Ein Teil des Signals fließt zurück in den Filter und verändert seine Anregung.
13 6|Steiner Bandpass|Hör auf den schmaleren, vokalartigen Ton.|Dasselbe Modell unterdrückt nun zusätzlich die tiefen Anteile.
13 7|Steiner Hochpass|Das Rauschen tritt gegenüber dem Bass hervor.|Der obere Frequenzbereich passiert den Filter leichter als der untere.
13 8|Ladder 24|Der Bass kehrt zurück. Die Höhen fallen steil ab.|Vier Filterstufen ergeben zusammen eine Flanke von etwa 24 Dezibel pro Oktave.
13 9|Ladder 12|Die Höhen werden wieder deutlicher.|Die flachere Flanke lässt mehr Obertöne oberhalb der Grenze stehen.
14 45|Key Tracking|Spiele tiefe und hohe Tasten im Wechsel.|Die Grenzfrequenz folgt der Tonhöhe. Hohe Noten öffnen das Filter weiter.
0 48|Platz für Bewegung|Der Grundklang wird dunkler.|Eine tiefere Ausgangsgrenze lässt mehr Spielraum für die nächste Filterbewegung.
15 47|Filterhüllkurve|Schlage eine Taste neu an. Der Ton startet hell und wird dunkler.|Die Hüllkurve hebt die Grenze beim Anschlag an und fällt dann ab.
17 64|Filter Attack|Die Helligkeit baut sich langsamer auf.|Die Filterhüllkurve braucht länger bis zu ihrem Spitzenwert.
18 80|Filter Decay|Halte die Taste nach dem hellsten Punkt.|Ein längerer Abfall verzögert den Weg zum gehaltenen Filterwert.
19 77|Filter Sustain|Der gehaltene Ton bleibt heller.|Die Hüllkurve sinkt nur bis zum neuen Haltewert.
39 8300|Amp Attack|Schlage eine neue Note an. Sie schwillt weich an.|Die Lautstärke steigt über etwa eine Viertelsekunde an.
41 14000|Amp Sustain|Halte die Taste. Der Ton wird nach dem Anschlag leiser.|Der Verstärker sinkt nach der Spitze auf einen niedrigeren Haltepegel.
40 11200|Amp Decay|Der Pegel fällt gemächlicher zum Haltewert.|Decay bestimmt die Dauer des Übergangs nach der Lautstärkespitze.
42 6100|Amp Release|Lass die Taste los. Der Klang klingt nach.|Der Verstärker blendet langsamer aus. Kleinere Rohwerte verlängern hier die Zeit.
20 105|Filter Release|Achte beim Loslassen auf die Helligkeit des Nachklangs.|Das Filter schließt langsamer, während die Lautstärke bereits abnimmt.
16 1|Verzerrung|Hör auf die rauen Spitzen beim Anschlag.|Eine nichtlineare Kennlinie verändert die Wellenform und erzeugt Obertöne.
31 1|LFO auf Cutoff|Halte den Ton. Die Helligkeit pendelt regelmäßig.|Ein langsamer Oszillator bewegt die Filtergrenze immer wieder auf und ab.
37 45|LFO Tempo|Die Helligkeit pulsiert schneller.|Der LFO durchläuft pro Sekunde mehr Perioden.
38 1|Dreieck als LFO|Die Bewegung kehrt an den Enden abrupter um.|Ein Dreieck steigt und fällt gleichmäßig. Ein Sinus bremst vor der Umkehr ab.
38 2|Rechteck als LFO|Der Ton springt zwischen hell und dunkel.|Der Modulator wechselt direkt zwischen zwei Werten.
33 9|Modulationstiefe|Die Sprünge werden kleiner.|Depth verkleinert den Ausschlag um die eingestellte Grenzfrequenz.
34 2|Hüllkurve auf Pitch|Spiele kurze Noten. Die Tonhöhe folgt nun dem Anschlag.|Der zweite Modulationsweg überträgt die Filterhüllkurve auf die Tonhöhe.
36 -5|Negative Modulation|Die Tonbewegung läuft in die andere Richtung.|Ein negatives Vorzeichen kehrt die Wirkung der Hüllkurve um.
11 15|Vibrato|Halte eine Note. Ihre Höhe schwankt wiederholt.|Vibrato variiert die Frequenz periodisch um den gespielten Ton.
29 1|Unison Dual|Der Klang wird breiter.|Eine leicht verstimmte Kopie erzeugt zusätzliche Schwebungen.
30 35|Unison Detune|Das Stimmenpaar driftet stärker auseinander.|Mehr Verstimmung vergrößert den Frequenzunterschied.
29 2|Unison Triple|Die Schwebung wird dichter.|Eine weitere Stimme erzeugt zusätzliche Frequenzabstände.
28 1|Glide|Spiele nacheinander zwei weit entfernte Tasten.|Die Tonhöhe gleitet vom vorherigen Wert zum neuen Ziel. Vergleiche mit Stufe 62.""".splitlines()
base=[127,0,0,0,55,0,0,0,0,0,0,0,6,0,0,0,0,0,40,0,50,0,0,0,1,0,2,75,0,0,12,0,1,28,0,0,5,8,0,500,4096,32767,15800,18000]
tasks=[
(1,'Spiele zwei Oktaven. Was bleibt gleich, was ändert sich?'),
(2,'Minilogue: VCO 2 einblenden. Am MicroBrute mischst du Wellen desselben Oszillators.'),
(8,'Minilogue: Stelle die Oktave erst nach Gehör ein. Prüfe danach den Schalter.'),
(14,'MicroBrute: Mische Sägezahn und Dreieck. Welche Welle macht den Ton heller?'),
(21,'Baue einen Bass. Vergleiche einen tiefen Grundton mit einem zugemischten Sub.'),
(27,'Schließe die Augen. Erkennst du den Filter am Verlust der Höhen?'),
(30,'MicroBrute: Vergleiche LP, BP und HP. Welche Stellung entfernt den Bass?'),
(35,'MicroBrute: Drehe Brute Factor vorsichtig auf. Vergleiche mit dem Steiner-Filter.'),
(38,'Minilogue: Vergleiche 2 POLE und 4 POLE bei gleicher Cutoff-Stellung.'),
(42,'Baue einen kurzen hellen Anschlag mit dunklem Ausklang. Nutze EG INT oder ENV Amt.'),
(46,'Baue erst ein Zupfinstrument, dann eine Fläche. Ändere nur die Lautstärkehüllkurve.'),

(52,'Minilogue: LFO auf Cutoff. Verdopple das Tempo, ohne den Ausschlag zu vergrößern.'),
(57,'Vergleiche eine einmalige Tonbewegung mit periodischem Vibrato. Was wiederholt sich?'),
(60,'Erzeuge Schwebungen am Minilogue mit zwei VCOs. Wie klingt eine engere Stimmung?'),
(63,'Baue ohne Vorlage Bass, Pluck und Lead. Erkläre vor jedem Dreh, was du hören wirst.')]
n=len(lessons)
assert n==63
rows=[]
course=[]
def font(size):
    for name in ['DejaVuSans-Bold.ttf','arialbd.ttf']:
        try:return ImageFont.truetype(name,size)
        except OSError:pass
    raise RuntimeError('Install DejaVu Sans Bold')
strips=[Image.new('RGB',(1190,194*n),'#f2f1eb') for _ in range(2)]
def line(part,y,s,size,color='#191919'):
    d=ImageDraw.Draw(strips[part])
    while d.textlength(s,font=font(size))>1145:size-=1
    assert size>=18,s
    d.text((16,(i-1)*194+y),s,font=font(size),fill=color)
for i,l in enumerate(lessons,1):
    edit,title,ear,why=l.split('|')
    k,v=map(int,edit.split())
    assert i==1 or base[k]!=v
    base[k]=v
    rows.append(base[:])
    course.append(dict(title=title,ear=ear,why=why,task=[t for start,t in tasks if start<=i][-1],key=k,values=base[:]))
    line(0,4,'BEAST   /   %02d   VON   %02d      +      %s'%(i,n,title),39,'#b83c07')
    line(0,77,ear,29)
    line(0,138,why,26)
    line(1,20,'SELBST SPIELEN',22,'#b83c07')
    line(1,64,[t for start,t in tasks if start<=i][-1],26)
    line(1,141,'0 % = vorher    /    100 % = jetzt    /    Bei Schaltern wechselt der Wert ab 50 %.'
         if i>1 else 'Starte bei 100 %. Spiele jede Stufe erneut an. Drehe dann Lektion einen Schritt weiter.',22)
for j,img in enumerate(strips):img.save('assets/lesson%d.png'%j)
write('course.json',json.dumps(course,ensure_ascii=False))
write('course.js','export default '+json.dumps(course,ensure_ascii=False,separators=(',',':'))+';\n')
write('steps.json',json.dumps(rows))
write('generate.js',"""import {specs,validPatch} from './web/patches.js'
import {readFileSync,writeFileSync} from 'node:fs'
const rows=JSON.parse(readFileSync('steps.json'))
for(const values of rows)if(!validPatch({values,name:'Learn'}))throw Error('invalid step')
const defs=rows.map(row=>'{'+row.filter((_,k)=>k!==21).join(',')+'}')
writeFileSync('src/steps.inc',defs.join(',\\n'))
const discrete=specs.filter((_,k)=>k!==21).map(s=>s.options?1:0)
writeFileSync('src/discrete.inc',discrete.join(','))
const controls=['Lektion','Anteil','Volume'].map(param=>({param,widget:'knob'}))
const art=[0,1].map(j=>({image:'lesson'+j+'.png',x:45,y:200+j*194,w:1190,h:194,param:'Lektion',frames:rows.length}))
writeFileSync('ui.json',JSON.stringify({qlinkGroups:'rows',knobImage:'dial.png',knobFrames:127,
style:{background:'fff2f1eb',text:'ff121212',muted:'ff252525',accent:'ffff622e'},
pages:[{name:'LEARN',controls,art}]}))
writeFileSync('presets/presets.json',JSON.stringify({presets:[{name:'Start',number:0,values:{lesson:1,amount:100,volume:18000}}]}))
""")
plugin=json.loads(Path('plugin.json').read_text())
plugin.update(name='BEAST LEARN',uid='AbL1',description='63 lessons in subtractive synthesis')
write('plugin.json',json.dumps(plugin))
s=Path('src/Beast.cpp').read_text().replace('ANALOGBEAST','BEAST LEARN').replace("'M','1'","'L','1'")
def splice(a,b,new):
    global s
    s=s[:s.index(a)]+new+s[s.index(b,s.index(a)):]
splice('#include "params.inc"','    struct Key',"""        addParam(intParam("lesson","Lektion",1,63,1));
        addParam(intParam("amount","Anteil",0,100,100));
        addParam(intParam("volume","Volume",0,32767,18000));
    }
""")
splice('        set(triggerIndex','        std::fill_n(mix','')
splice('    void randomize','    void block','')
splice('        // Consume','        int e=0','')
a=s.index('        int p[38]')
b=s.index('            Op1fVoiceBlock',a)
s=s[:a]+"""        static constexpr int steps[][43]={
#include "steps.inc"
        };
        static constexpr bool discrete[]={
#include "discrete.inc"
        };
        const int lesson=getInt(0)-1, amount=getInt(1);
        auto value=[&](int k){
            if(k==42)return getInt(2);
            int a=steps[lesson?lesson-1:0][k], b=steps[lesson][k];
            return discrete[k]?(amount<50?a:b):a+((b-a)*amount)/100;
        };
"""+s[a:b].replace('getInt(','value(')+s[b:]
write('src/Beast.cpp',s)
write('build.sh',Path('build.sh').read_text().replace('PYTHONPATH="$sdk/tools" python3 touch.py',''))
subprocess.run(['node','generate.js'],check=True)
print(dest)
if '--prepare' not in sys.argv:
    if (root/'.sdk').is_dir():os.environ.setdefault('MPC_SDK',str(root/'.sdk'))
    subprocess.run(['sh','build.sh'],check=True)
