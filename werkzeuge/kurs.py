import json,chess,chess.engine as ce
# f Stellung (fehlt sie, gilt die vorige), t Text, a Pfeile, h Felder, o=1 Weiß unten; Frage q mit m Zügen / s Feldern / c Auswahl+i; ok, no {Antwort:Text}, nx sonst; z Merksatz, u Übung
S0=chess.STARTING_FEN
RO='r3k2r/pppq1ppp/2npbn2/2b1p3/2B1P3/2NPBN2/PPPQ1PPP/R3K2R w KQkq - 0 1'
SM='r1bqkbnr/pppp1ppp/2n5/4p2Q/2B1P3/8/PPPP1PPP/RNB1K1NR b KQkq - 0 1'
ZA='3r2k1/pp3ppp/8/3n4/8/1B6/PP3PPP/3R2K1 w - - 0 1'
K=[('Grundlagen',[
('brett','Brett und Züge',[
 dict(f=S0,t='Willkommen! Wir gehen Schritt für Schritt durchs Schach. Jedes Feld hat einen Namen: erst der Buchstabe unten, dann die Zahl links. Das markierte Feld heißt e4.',h=['e4']),
 dict(q='Finde das Feld f7 und tippe darauf.',s=['f7'],ok='Dort steht ein schwarzer Bauer, den am Anfang nur der König beschützt. Das wird später noch wichtig.',nx='Suche unten den Buchstaben f und gehe von dort nach oben bis zur 7.'),
 dict(t='Züge schreibt man kurz auf: K König, D Dame, T Turm, L Läufer, S Springer. Sf3 heißt: Springer nach f3. Ein x bedeutet Schlagen, ein + bedeutet Schach.',a=['g1f3']),
 dict(q='Spiele e4. Es steht kein Buchstabe davor, also zieht ein Bauer.',m=['e2e4'],ok='Aus der Grundstellung darf ein Bauer zwei Felder gehen, danach immer nur eins.',no=dict(e2e3='Das war e3. Vom Startfeld aus darf der Bauer zwei Felder gehen.'),nx='Nimm den Bauern vor deinem König und ziehe ihn auf e4.'),
 dict(f='4k3/8/8/8/3R4/8/8/4K3 w - - 0 1',t='Der Turm zieht gerade, so weit er will. Der Läufer macht dasselbe schräg. Die Dame kann beides. Der König geht in jede Richtung, aber nur ein Feld.',a=['d4d8','d4a4','d4h4','d4d1']),
 dict(f='6k1/8/8/8/3N4/8/8/6K1 w - - 0 1',t='Der Springer zieht zwei Felder gerade und eins zur Seite. Nur er darf dabei über andere Figuren springen.',h=['b3','b5','c2','c6','e2','e6','f3','f5']),
 dict(f='6k1/5ppp/2r5/8/3N4/8/5PPP/6K1 w - - 0 1',q='Schlage mit dem Springer den schwarzen Turm.',m=['d4c6'],ok='Zwei Felder hoch, eins nach links. Wer schlägt, stellt sich auf das Feld der geschlagenen Figur.',nx='Vom Springer aus zwei Felder nach oben und eins nach links.'),
 dict(f='4k3/8/8/3p1p2/4P3/8/8/4K3 w - - 0 1',t='Der Bauer ist ein Sonderling: Er zieht geradeaus, schlägt aber schräg nach vorn. Dieser hier könnte auf d5 oder auf f5 schlagen.',a=['e4d5','e4f5']),
 dict(z=1,t='Merke: Buchstabe plus Zahl nennt das Feld. Der Springer springt, der Bauer schlägt schräg.')]),
('werte','Was Figuren wert sind',[
 dict(f=S0,t='Nicht jede Figur ist gleich stark. Gerechnet wird in Bauern: Springer und Läufer zählen je 3, der Turm 5, die Dame 9. Der König ist unbezahlbar.'),
 dict(q='Du gibst einen Turm und bekommst dafür Springer und Läufer. Lohnt sich das?',c=['Ja','Nein'],i=0,ok='Du gibst 5 und bekommst 3 plus 3, also 6.',nx='Rechne nach: Der Turm zählt 5, Springer und Läufer je 3.'),
 dict(f='r5k1/5ppp/8/7n/8/5B2/5PPP/6K1 w - - 0 1',q='Dein Läufer kann zwei Figuren schlagen. Nimm die wertvollere.',m=['f3a8'],ok='Der Turm bringt 5, der Springer nur 3.',no=dict(f3h5='Der Springer bringt 3. Schau die lange Diagonale nach links oben an.'),nx='Der Läufer soll schlagen. Folge seinen beiden Diagonalen.'),
 dict(f='6k1/5ppp/4p3/3p4/8/8/3Q1PPP/6K1 w - - 0 1',q='Die Dame könnte den Bauern auf d5 schlagen. Gute Idee?',c=['Ja','Nein'],i=1,a=['d2d5'],ok='Der Bauer e6 schlägt zurück. Du bekämst 1 und verlörst 9.',nx='Schau dir den Bauern auf e6 an. Was kann er nach Dxd5 tun?'),
 dict(f='3r2k1/5ppp/8/8/8/3n4/5PPP/3R2K1 w - - 0 1',q='Dein Turm schlägt den Springer, der schwarze Turm schlägt zurück. Was kostet dich das?',c=['Nichts','2','5'],i=1,a=['d1d3','d8d3'],ok='Du gibst 5 und bekommst 3. Das sind 2 Bauern Verlust.',nx='Ziehe ab: Wert des Turms minus Wert des Springers.'),
 dict(z=1,t='Merke: 1, 3, 3, 5, 9. Rechne vor jedem Schlagen kurz mit, was du bekommst und was du danach verlierst.')]),
('schach','Schach abwehren',[
 dict(f='4r1k1/5ppp/8/8/8/8/3B1PPP/4K3 w - - 0 1',t='Schach heißt: Der König wird angegriffen. Hier zielt der Turm auf ihn. Darauf musst du sofort reagieren, ein anderer Zug ist nicht erlaubt.',a=['e8e1']),
 dict(t='Es gibt drei Auswege: den König wegziehen, eine Figur dazwischenstellen oder den Angreifer schlagen.',a=['e1f1','d2e3']),
 dict(q='Stelle eine Figur zwischen Turm und König.',m=['d2e3'],ok='Der Läufer blockt, und der Bauer f2 beschützt ihn.',nx='Auch das ist ein Ausweg. Ich möchte aber den Läufer dazwischen sehen.'),
 dict(f='6k1/5ppp/8/8/8/2N5/5PPP/3r2K1 w - - 0 1',q='Wieder Schach. Weglaufen und Blocken gehen nicht. Was bleibt?',m=['c3d1'],ok='Der Angreifer ist weg. Prüfe das am besten zuerst, denn Schlagen bringt auch noch Material.',nx='Welche deiner Figuren kann den Turm schlagen?'),
 dict(f='3k4/8/8/8/8/8/8/R3K3 w - - 0 1',q='Jetzt du: Gib mit dem Turm Schach.',m=['a1a8','a1d1'],ok='Der König steht in der Linie des Turms und muss reagieren.',nx='Der Turm muss auf die Reihe oder die Linie des schwarzen Königs.'),
 dict(z=1,t='Merke: Schlagen, dazwischenstellen, wegziehen. Prüfe bei jedem Schach alle drei Auswege, bevor du ziehst.')]),
('matt','Matt und Patt',[
 dict(f='R5k1/5ppp/8/8/8/8/5PPP/6K1 b - - 0 1',o=1,t='Das ist Matt: Der König steht im Schach, und keiner der drei Auswege funktioniert. Die eigenen Bauern sperren ihn ein. Weiß hat gewonnen.',a=['a8g8']),
 dict(f='6k1/8/6K1/8/8/8/8/3Q4 w - - 0 1',q='Setze mit der Dame matt.',m=['matt'],ok='Dein König nimmt dem Gegner die Felder f7, g7 und h7. Dame und König arbeiten zusammen.',nx='Der schwarze König entkommt noch. Er steht am oberen Rand: Greif ihn auf dieser Reihe an.'),
 dict(f='7k/5Q2/6K1/8/8/8/8/8 b - - 0 1',o=1,t='Und das ist Patt: Schwarz ist am Zug, steht nicht im Schach, hat aber keinen erlaubten Zug mehr. Dann endet die Partie unentschieden, trotz deiner Dame!',h=['g8','g7','h7']),
 dict(f='k7/2Q5/8/8/8/8/8/2K5 b - - 0 1',o=1,q='Schwarz ist am Zug. Was ist das?',c=['Matt','Patt'],i=1,ok='Kein Feld ist mehr frei, aber niemand greift den König an.',nx='Greift die Dame den König auf a8 gerade an?'),
 dict(f='k7/1Q6/1K6/8/8/8/8/8 b - - 0 1',o=1,q='Und hier, wieder mit Schwarz am Zug?',c=['Matt','Patt'],i=0,ok='Die Dame gibt Schach und ist vom König gedeckt. Es gibt keinen Ausweg.',nx='Diesmal steht die Dame direkt neben dem König und greift ihn an.'),
 dict(f='7k/8/5K2/8/8/8/8/6Q1 w - - 0 1',q='Setze matt, und tappe nicht ins Patt.',m=['matt'],ok='Die Dame steht direkt vor dem König, und dein König deckt sie.',no=dict(g1g6='Patt! Schwarz hat kein Feld mehr und steht nicht im Schach.'),nx='Noch kein Matt. Stelle die Dame direkt vor den König, gedeckt von deinem.'),
 dict(z=1,u='matt1',t='Merke: Matt ist Schach ohne Ausweg. Patt heißt: kein Schach, aber auch kein Zug. Lass dem Gegner im Endspiel ein Feld frei.')]),
('rochade','Die Rochade',[
 dict(f=RO,t='In der Mitte wird es für den König schnell gefährlich. Mit der Rochade bringst du ihn in einem Zug in Sicherheit und holst gleichzeitig den Turm ins Spiel.',h=['e1']),
 dict(t='So geht es: Der König zieht zwei Felder zur Seite, und der Turm stellt sich direkt auf seine andere Seite. Nur hier bewegst du zwei Figuren in einem Zug.',a=['e1g1','h1f1']),
 dict(q='Mach die kurze Rochade: Ziehe den König von e1 nach g1.',m=['e1g1'],ok='Der König steht sicher hinter drei Bauern. Geschrieben wird das O-O.',no=dict(e1c1='Das war die lange Rochade nach links. Probiere zuerst die kurze nach rechts.'),nx='Ziehe den König selbst, und zwar zwei Felder nach rechts.'),
 dict(q='Und jetzt lang: Der König zieht nach links auf c1.',m=['e1c1'],ok='Geschrieben wird das O-O-O. Der Turm steht danach auf d1 schon mitten im Spiel.',no=dict(e1g1='Das war die kurze. Diesmal nach links.'),nx='Ziehe den König zwei Felder nach links.'),
 dict(t='Dafür gibt es Bedingungen: König und dieser Turm haben noch nie gezogen, und zwischen ihnen stehen keine Figuren.',h=['f1','g1','b1','c1','d1']),
 dict(t='Außerdem darf der König nicht im Schach stehen, kein angegriffenes Feld überqueren und auf keinem landen.'),
 dict(f='4k3/ppp2ppp/b7/8/8/8/PPP2PPP/R3K2R w KQ - 0 1',q='Darf Weiß hier kurz rochieren, also nach rechts?',c=['Ja','Nein'],i=1,ok='Der Läufer greift f1 an, und darüber müsste der König. Nach links dürfte Weiß rochieren.',nx='Verfolge die Diagonale des Läufers auf a6.'),
 dict(z=1,t='Merke: König zwei Felder, Turm auf die andere Seite. Rochiere früh, am besten in den ersten zehn Zügen.')]),
('bauern','Besondere Bauernzüge',[
 dict(f='8/4P3/8/8/8/2k5/8/6K1 w - - 0 1',t='Ein Bauer kann nie zurück. Kommt er aber auf der letzten Reihe an, verwandelt er sich in eine andere Figur. Fast immer nimmt man die Dame.',a=['e7e8']),
 dict(q='Ziehe den Bauern nach e8 und wähle die Dame.',m=['e7e8q'],ok='Aus 1 wurde 9. Deshalb sind Bauern kurz vor dem Ziel so gefährlich.',nx='Der Bauer soll nach e8 und dort zur Dame werden.'),
 dict(f='4k3/8/8/3pP3/8/8/8/4K3 w - d6 0 1',t='Nun die seltsamste Regel: en passant, französisch für „im Vorbeigehen“. Schwarz ist gerade mit dem Bauern zwei Felder von d7 nach d5 gezogen.',a=['d7d5']),
 dict(t='Bei nur einem Schritt stünde er auf d6, und du könntest ihn schlagen. Damit er dir nicht entwischt, darfst du ihn trotzdem dort schlagen, aber nur sofort.',h=['d6']),
 dict(q='Schlage en passant: Ziehe von e5 nach d6.',m=['e5d6'],ok='Dein Bauer steht auf d6, und der schwarze ist von d5 verschwunden.',nx='Der Bauer auf e5 zieht schräg nach links oben, auf das leere Feld d6.'),
 dict(q='Du machst zuerst einen anderen Zug. Darfst du danach noch en passant schlagen?',c=['Ja','Nein'],i=1,ok='Das Recht gilt nur für den direkt nächsten Zug.',nx='Denk an das Wort „sofort“ von eben.'),
 dict(z=1,u='umwandlung',t='Merke: Am Ende des Bretts wird der Bauer zur Dame. En passant geht nur gegen einen Doppelschritt direkt neben dir, und nur sofort.')])]),
('Sicher spielen',[
('droht','Was droht?',[
 dict(f=SM,t='Du spielst Schwarz. Nach jedem Zug des Gegners fragst du dich zuerst: Was will er damit? Weiß hat gerade die Dame nach h5 gestellt.',h=['h5']),
 dict(q='Dame h5 und Läufer c4 zielen auf dasselbe Feld. Tippe darauf.',s=['f7'],ok='Es ist das Feld, das nur dein König beschützt.',no=dict(e5='Darauf zielt nur die Dame, und dein Springer deckt den Bauern.'),nx='Verfolge die Diagonalen von Dame und Läufer, bis sie sich treffen.'),
 dict(t='Weiß droht Dxf7 matt. Dein König darf die Dame nicht schlagen, weil der Läufer sie deckt. Das nennt man Schäfermatt, und Anfänger verlieren oft dagegen.',a=['h5f7','c4f7']),
 dict(q='Wehre das Matt ab und greife dabei die Dame an.',m=['g7g6'],ok='Der Bauer versperrt der Dame den Weg und greift sie an. Sie muss weichen, und du bist gut im Spiel.',no=dict(g8f6='Das greift die Dame an, aber Dxf7 ist trotzdem matt.',d8e7='Das deckt f7 und ist gut spielbar. Welcher Bauernzug greift zusätzlich die Dame an?',d8f6='Das deckt f7. Welcher Bauernzug greift zusätzlich die Dame an?',g8h6='Das deckt f7. Welcher Bauernzug greift zusätzlich die Dame an?'),nx='Ein kleiner Bauernzug sperrt die Dame aus und greift sie an.'),
 dict(f='6k1/1b3ppp/8/8/4N3/8/5PPP/3R2K1 w - - 0 1',q='Jetzt hast du Weiß. Welche deiner Figuren ist bedroht? Tippe darauf.',s=['e4'],ok='Der Läufer b7 zielt auf den Springer, und niemand beschützt ihn.',nx='Schau, wohin der schwarze Läufer auf b7 zielt.'),
 dict(z=1,t='Merke: Nach jedem Zug des Gegners zuerst fragen: Was droht? Erst danach kommt dein eigener Plan.')]),
('ungedeckt','Ungedeckte Figuren',[
 dict(f='r5k1/5ppp/2n5/8/8/7P/5PP1/2R3K1 w - - 0 1',t='Eine Figur ist gedeckt, wenn eine andere zurückschlagen könnte. Den Springer auf c6 beschützt niemand. Er ist ungedeckt, man sagt auch: Er hängt.',a=['c1c6']),
 dict(q='Hol dir den Springer.',m=['c1c6'],ok='Drei Bauern Gewinn, ohne etwas zu geben. So entscheiden sich die meisten Anfängerpartien.',nx='Dein Turm auf c1 hat freie Bahn.'),
 dict(f='3r2k1/p4pp1/1pn4p/3b3n/8/8/5PPP/3QR1K1 w - - 0 1',q='Genau eine schwarze Figur ist ungedeckt. Tippe darauf.',s=['h5'],ok='Der Springer am Rand steht allein. Alle anderen passen aufeinander auf.',no=dict(d5='Den Läufer deckt der Turm auf d8.',c6='Den Springer deckt der Läufer auf d5.',d8='Den Turm deckt der Springer auf c6.'),nx='Gehe Figur für Figur durch: Wer könnte dort zurückschlagen?'),
 dict(q='Und jetzt schlage sie.',m=['d1h5'],ok='Ungedeckt und angreifbar, mehr brauchst du nicht.',no=dict(d1d5='Der Läufer ist gedeckt: Der Turm nähme deine Dame.'),nx='Welche deiner Figuren zielt schräg auf h5?'),
 dict(f='r4rk1/ppq2ppp/2p2n2/1B6/8/5N2/3Q1PPP/3R2K1 w - - 0 1',q='Schau auch auf dich selbst: Welche weiße Figur ist angegriffen?',s=['b5'],ok='Der Bauer c6 greift den Läufer an, und niemand deckt ihn. Jetzt müsstest du handeln.',no=dict(h2='Darauf zielt die Dame, aber König und Springer decken den Bauern.'),nx='Denk daran: Bauern schlagen schräg. Welcher schwarze Bauer trifft etwas?'),
 dict(z=1,u='haengend',t='Merke: Suche vor jedem Zug hängende Figuren, zuerst beim Gegner, dann bei dir.')]),
('retten','Figuren retten',[
 dict(f='4r1k1/5ppp/8/8/4N3/8/5PPP/6K1 w - - 0 1',t='Dein Springer ist angegriffen. Du hast vier Möglichkeiten: den Angreifer schlagen, wegziehen, decken oder etwas dazwischenstellen.',a=['e8e4']),
 dict(q='Decke den Springer mit einem Bauern.',m=['f2f3'],ok='Schlägt der Turm jetzt, nimmst du zurück: 5 gegen 3 für dich. Der Angriff läuft ins Leere.',nx='Ein Bauer deckt schräg nach vorn. Von f3 aus träfe er e4.'),
 dict(f='6k1/5pp1/7p/3p4/2Q5/1P6/5PPP/6K1 w - - 0 1',q='Ein Bauer greift deine Dame an. Dein Bauer b3 deckt sie. Reicht das?',c=['Ja','Nein'],i=1,a=['d5c4'],ok='Du verlörst 9 und bekämst 1. Decken hilft nur, wenn der Angreifer mindestens so viel wert ist.',nx='Rechne den Tausch durch: Dame gegen Bauer.'),
 dict(q='Also rette die Dame. Prüfe zuerst, ob du den Angreifer schlagen kannst.',m=['c4d5'],ok='Der Bauer war selbst ungedeckt. Gerettet und einen Bauern gewonnen.',nx='Ist der Bauer auf d5 gedeckt?'),
 dict(z=1,t='Merke: Schlagen, wegziehen, decken, dazwischenstellen. Decken hilft nicht, wenn eine billige Figur eine teure angreift.')]),
('tausch','Richtig abtauschen',[
 dict(f='5k2/4qppp/8/8/8/2N1Q3/5PPP/6K1 w - - 0 1',t='Schlagen beide Seiten gleich viel, ist das ein Abtausch. Ob er gut ist, hängt davon ab, wer vorn liegt. Zähle hier zuerst nach.'),
 dict(q='Du hast einen Springer mehr. Solltest du die Damen tauschen?',c=['Ja','Nein'],i=0,ok='Je weniger Figuren übrig sind, desto schwerer wiegt dein Vorsprung.',nx='Stell dir das Brett ohne die Damen vor. Wer hat dann noch eine Figur?'),
 dict(q='Dann tausche.',m=['e3e7'],ok='Der König nimmt zurück. Übrig bleibt dein Springer, und die gefährliche schwarze Dame ist weg.',nx='Deine Dame hat auf der e-Linie freie Bahn.'),
 dict(q='Umgekehrt: Du liegst zurück. Was tust du?',c=['Tauschen','Figuren behalten'],i=1,ok='Mit vielen Figuren macht der Gegner leichter noch Fehler.',nx='Der Tausch hilft dem, der vorn liegt.'),
 dict(f='r4rk1/ppp2ppp/3p1n2/6B1/8/8/PPP2PPP/R4RK1 w - - 0 1',q='Weiß schlägt auf f6, der Bauer g7 nimmt zurück. Wer gewinnt Material?',c=['Weiß','Schwarz','Niemand'],i=2,a=['g5f6','g7f6'],ok='3 gegen 3. Trotzdem ist Weiß zufrieden: Der Bauernschutz vor dem schwarzen König ist aufgerissen.',nx='Läufer und Springer: Was sind sie wert?'),
 dict(z=1,t='Merke: Liegst du vorn, tausche Figuren. Liegst du hinten, behalte sie.')]),
('zaehlen','Angreifer zählen',[
 dict(f=ZA,t='Auf ein Feld zielen oft mehrere Figuren. Dann zählst du, wie viele angreifen und wie viele verteidigen. Hier geht es um den Springer auf d5.',h=['d5']),
 dict(q='Wie viele weiße Figuren greifen d5 an?',c=['1','2','3'],i=1,ok='Läufer b3 und Turm d1.',nx='Schau auf die Diagonale des Läufers und die Linie des Turms.'),
 dict(q='Und wie viele schwarze Figuren decken d5?',c=['0','1','2'],i=1,a=['b3d5','d1d5'],ok='Nur der Turm d8. Es steht 2 gegen 1, also kannst du schlagen.',nx='Wer könnte auf d5 zurückschlagen?'),
 dict(q='Schlage, und zwar mit der billigeren Figur zuerst.',m=['b3d5'],ok='Nimmt der Turm zurück, schlägst du ihn mit deinem Turm. Der Springer ist gewonnen.',no=dict(d1d5='Das gewinnt auch. Beginne trotzdem mit der billigeren Figur, dann riskierst du weniger.'),nx='Läufer 3, Turm 5. Welcher ist billiger?'),
 dict(f='3r2k1/pp3ppp/4p3/3n4/8/1B6/PP3PPP/3R2K1 w - - 0 1',q='Jetzt deckt auch der Bauer e6. Lohnt es sich, mit dem Turm auf d5 zu schlagen?',c=['Ja','Nein'],i=1,a=['d1d5','e6d5'],ok='Es steht 2 gegen 2, und du gäbst 5 für 3.',nx='Zähle neu und denk an den Wert deines Turms.'),
 dict(z=1,u='gewinn',t='Merke: Mehr Angreifer als Verteidiger, dann schlagen. Und die billigste Figur geht zuerst.')]),
('check','Der Sicherheitscheck',[
 dict(f='3r2k1/p4ppp/8/8/8/8/5PPP/R5K1 w - - 0 1',t='Nun fügen wir alles zusammen. Bevor du ziehst, stell dir vor, der Zug wäre schon gespielt. Welches Schach, welches Schlagen, welche Drohung hat der Gegner dann?'),
 dict(q='Weiß will den Bauern a7 schlagen. Auf welchem Feld setzt Schwarz danach matt?',s=['d1'],a=['a1a7'],ok='Der Turm kommt nach d1. Deine Grundreihe ist leer, und die eigenen Bauern sperren den König ein.',nx='Der schwarze Turm steht auf der offenen d-Linie. Wie weit kommt er?'),
 dict(q='Gib deinem König ein Fluchtfeld: Ziehe den Bauern am Rand ein Feld vor.',m=['h2h3'],ok='Jetzt hat der König ein Luftloch auf h2, und diese Falle ist entschärft.',nx='Ich meine den Bauern auf h2.'),
 dict(f='6k1/5pp1/1p1p3p/p2R4/8/7P/5PP1/6K1 w - - 0 1',q='Dein Turm kann zwei Bauern schlagen. Einer ist vergiftet. Nimm den anderen.',m=['d5d6'],ok='Der Bauer d6 war ungedeckt. Genau so prüfst du ab jetzt jeden Zug.',no=dict(d5a5='Der Bauer b6 schlägt zurück, und der Turm ist weg.'),nx='Der Turm soll schlagen. Welcher der beiden Bauern ist gedeckt?'),
 dict(z=1,u='partie',t='Merke: Schachs, Schlagzüge, Drohungen. Stell dir diese drei Fragen vor jedem Zug. Spiel jetzt eine Partie und probiere es aus.')])])]
K+=[('Taktik',[
('gabel','Die Gabel',[
 dict(f='r3k3/ppp2ppp/8/3N4/8/8/PPP2PPP/4K3 w - - 0 1',t='Eine Gabel greift zwei Figuren auf einmal an. Der Gegner kann nur eine retten. Der Springer ist darin der Meister, denn keine andere Figur zieht so wie er.',a=['d5c7']),
 dict(q='Schlage auf c7 und gable König und Turm.',m=['d5c7'],ok='Der König muss reagieren, denn er steht im Schach. Der Turm bleibt zurück.',nx='Der Springer soll auf c7 schlagen.'),
 dict(f='r3k3/ppN2ppp/8/8/8/8/PPP2PPP/4K3 b - - 0 1',v='e8d7',q='Der König ist ausgewichen. Hol dir den Turm.',m=['c7a8'],ok='Ein Bauer und ein Turm in zwei Zügen. So stark ist eine Gabel.',nx='Der Turm steht noch in der Ecke.'),
 dict(f='6k1/5ppp/2q5/3N4/8/8/5PPP/6K1 w - - 0 1',q='Auf welchem Feld gabelt der Springer König und Dame? Tippe darauf.',s=['e7'],ok='Von e7 aus trifft er g8 und c6. Suche immer Felder, von denen aus er zwei Ziele erreicht.',no=dict(f6='Dort gäbe er zwar Schach, aber der Bauer g7 schlägt ihn.'),nx='Welches Feld ist einen Springerzug von g8 und zugleich einen von c6 entfernt?'),
 dict(q='Dann zieh.',m=['d5e7'],ok='Schach! Danach fällt die Dame.',nx='Der Springer gehört nach e7.'),
 dict(f='6k1/5ppp/8/2b1n3/8/2P4P/3P1PP1/6K1 w - - 0 1',q='Auch Bauern können gabeln. Finde den Bauernzug.',m=['d2d4'],ok='Der Bauer greift Läufer und Springer an und ist selbst vom Bauern c3 gedeckt.',nx='Ein Bauer schlägt schräg. Wo träfe er c5 und e5 zugleich?'),
 dict(z=1,u='gabel',t='Merke: Suche Felder, von denen aus eine Figur zwei Ziele trifft. Am besten ist eines davon der König.')]),
('doppel','Doppelangriff der Dame',[
 dict(f='r5k1/6pp/8/8/8/8/5PPP/3Q2K1 w - - 0 1',t='Die Dame greift in acht Richtungen an. Ihr Rezept: Schach geben und dabei eine ungedeckte Figur treffen. Hier ist der Turm a8 ungedeckt.',h=['g8','a8']),
 dict(q='Gib so Schach, dass du auch den Turm angreifst.',m=['d1d5'],ok='Auf den Diagonalen stehen König und Turm. Beides kann Schwarz nicht retten.',nx='Suche ein Feld, das schräg zu g8 und schräg zu a8 liegt.'),
 dict(f='r5k1/6pp/8/3Q4/8/8/5PPP/6K1 b - - 0 1',v='g8h8',q='Greif zu.',m=['d5a8'],ok='Das ist sogar matt, denn die Grundreihe ist jetzt schutzlos.',nx='Der Turm auf a8 ist immer noch ungedeckt.'),
 dict(f='r1bqk2r/ppp2ppp/5n2/3p4/1b6/5N2/PP2PPPP/R1BQ1RK1 w kq - 0 1',q='Eine typische Eröffnungsfalle: Welche schwarze Figur ist ungedeckt? Tippe darauf.',s=['b4'],ok='Und der König steht noch in der Mitte. Das passt zusammen.',nx='Schau, welche Figur sich weit nach vorn gewagt hat.'),
 dict(q='Gib Schach und greife zugleich den Läufer an.',m=['d1a4'],ok='Schwarz muss das Schach abwehren, danach schlägst du auf b4.',nx='Von welchem Feld aus trifft die Dame e8 schräg und b4 gerade?'),
 dict(z=1,u='gabel',t='Merke: König offen und eine Figur ungedeckt? Dann suche ein Damenschach, das beides trifft.')]),
('fessel','Die Fesselung',[
 dict(f='4k3/ppp2ppp/2n5/1B6/3P4/8/PPP2PPP/6K1 w - - 0 1',t='Der Springer steht zwischen deinem Läufer und dem König. Zöge er weg, stünde der König im Schach. Er ist gefesselt.',a=['b5e8']),
 dict(q='Darf der Springer den Bauern auf d4 schlagen?',c=['Ja','Nein'],i=1,ok='Er würde den eigenen König ins Schach stellen. Das ist verboten.',nx='Was passiert auf der Diagonale, wenn der Springer verschwindet?'),
 dict(q='Eine gefesselte Figur kann nicht fliehen. Greif sie mit einem Bauern an.',m=['d4d5'],ok='Der Springer sitzt fest und geht verloren. Gefesselte Figuren greift man noch einmal an.',nx='Welcher Bauer kann den Springer auf c6 bedrohen?'),
 dict(f='r2qk2r/ppp2ppp/3p1n2/6B1/8/8/PPP2PPP/R2QK2R w KQkq - 0 1',q='Welche schwarze Figur ist hier gefesselt? Tippe darauf.',s=['f6'],ok='Er dürfte ziehen, denn hinter ihm steht nur die Dame. Aber dann ginge sie verloren.',nx='Verfolge die Diagonale deines Läufers auf g5.'),
 dict(f='4k3/ppp2ppp/8/4q3/8/8/PPP2PPP/3R1K2 w - - 0 1',q='Fessle die Dame an ihren König.',m=['d1e1'],ok='Sie kommt nicht mehr weg. Schlägt sie den Turm, nimmt dein König zurück: 9 gegen 5.',nx='Der Turm muss auf die Linie, auf der Dame und König stehen.'),
 dict(z=1,u='fesselung',t='Merke: Stehen zwei Figuren in einer Linie, suche die Fesselung. Greife die gefesselte Figur dann ein zweites Mal an.')]),
('spiess','Der Spieß',[
 dict(f='8/8/8/3k3r/8/8/6PP/R5K1 w - - 0 1',t='Der Spieß ist die umgekehrte Fesselung: Vorn steht die wertvolle Figur. Sie muss weichen, und du schlägst, was dahinter steht.',h=['d5','h5']),
 dict(q='Spieße König und Turm auf.',m=['a1a5'],ok='Der König steht im Schach und muss die Reihe verlassen.',nx='König und Turm stehen auf der fünften Reihe. Dorthin muss dein Turm.'),
 dict(f='8/8/8/R2k3r/8/8/6PP/6K1 b - - 0 1',v='d5e4',q='Der Weg ist frei.',m=['a5h5'],ok='Ein ganzer Turm gewonnen.',nx='Dein Turm hat jetzt freie Bahn auf der fünften Reihe.'),
 dict(f='6rk/6pp/4q3/8/8/1P6/5PPP/3R1BK1 w - - 0 1',q='Jetzt mit dem Läufer: Dame und Turm stehen auf einer Diagonale. Greif an.',m=['f1c4'],ok='Zieht die Dame weg, fällt der Turm. Der Bauer b3 deckt deinen Läufer.',nx='Die Diagonale läuft von c4 über e6 bis g8.'),
 dict(q='Die Dame steht vorn, der Turm dahinter. Wie heißt das?',c=['Fesselung','Spieß'],i=1,ok='Die wertvollere Figur vorn bedeutet Spieß. Die wertvollere hinten bedeutet Fesselung.',nx='Überlege: Welche der beiden Figuren ist mehr wert, die vordere oder die hintere?'),
 dict(z=1,u='spiess',t='Merke: Vorn wertvoll ist ein Spieß, hinten wertvoll eine Fesselung. Beides machen nur Läufer, Turm und Dame.')]),
('abzug','Der Abzug',[
 dict(f='4k3/pp3ppp/1q6/4N3/8/8/5PPP/4R1K1 w - - 0 1',t='Dein Springer verstellt dem eigenen Turm die Sicht auf den König. Zieht er weg, gibt der Turm Schach. Der Springer darf dabei tun, was er will.',a=['e1e8']),
 dict(q='Zieh den Springer so, dass er die Dame angreift.',m=['e5c4'],ok='Der Turm gibt Schach, der Springer bedroht die Dame. Zwei Angriffe in einem Zug.',nx='Von welchem sicheren Feld aus trifft der Springer b6?'),
 dict(f='4k3/pp3ppp/1q6/8/2N5/8/5PPP/4R1K1 b - - 0 1',v='e8f8',q='Der König ist ausgewichen. Hol dir die Dame.',m=['c4b6'],ok='Der Abzug ist eine der stärksten Waffen überhaupt.',nx='Dein Springer auf c4 kann schlagen.'),
 dict(q='Manchmal geben beide Figuren zugleich Schach. Was hilft gegen ein solches Doppelschach?',c=['Dazwischenstellen','König bewegen'],i=1,ok='Zwei Schachs kann man nicht mit einem Zug blocken. Der König muss selbst ziehen.',nx='Eine Figur kann sich nur vor einen der beiden Angreifer stellen.'),
 dict(f='r3kb1r/pp3ppp/8/8/3q4/3B4/PP3PPP/R2Q1RK1 w kq - 0 1',q='Dein Läufer steht zwischen den Damen. Zieh ihn mit Schach weg.',m=['d3b5'],ok='Schwarz muss den König retten, und deine Dame schlägt auf d4.',nx='Von welchem Feld aus trifft der Läufer den König auf e8?'),
 dict(z=1,u='abzug',t='Merke: Steht eine eigene Figur im Weg, prüfe, was passiert, wenn sie mit Drohung wegzieht.')])]),
('Mattbilder',[
('grund','Grundreihenmatt',[
 dict(f='6k1/5ppp/8/8/8/8/5PPP/3R2K1 w - - 0 1',t='Mattbilder sind Muster, die immer wiederkehren. Das häufigste kennst du schon: Die eigenen Bauern sperren den König auf seiner Grundreihe ein.',h=['f7','g7','h7']),
 dict(q='Setze matt.',m=['matt'],ok='Der König hat kein Fluchtfeld, und niemand kann blocken.',nx='Der Turm muss auf die Reihe des Königs.'),
 dict(f='r2r2k1/5ppp/8/8/8/8/3Q1PPP/3R2K1 w - - 0 1',q='Diesmal ist d8 gedeckt. Trotzdem ist es matt in zwei. Trau dich!',m=['d2d8'],ok='Ein Damenopfer! Schwarz hat nur eine Antwort: Der Turm schlägt zurück.',nx='Was passiert, wenn auf d8 zweimal geschlagen wird?'),
 dict(f='r2Q2k1/5ppp/8/8/8/8/5PPP/3R2K1 b - - 0 1',v='a8d8',q='Und jetzt der Schluss.',m=['matt'],ok='Zwei Angreifer gegen einen Verteidiger, wie beim Zählen aus Kapitel 2.',nx='Dein Turm schlägt auf d8.'),
 dict(z=1,u='grundreihe',t='Merke: Stehen drei Bauern vor dem König, schau auf die Grundreihe. Und gib deinem eigenen König rechtzeitig ein Luftloch.')]),
('treppe','Die Treppe',[
 dict(f='8/8/3k4/7R/6R1/8/8/6K1 w - - 0 1',t='Zwei Türme setzen ohne Hilfe matt. Einer sperrt eine Reihe, der andere gibt auf der nächsten Schach. So steigen sie wie auf einer Treppe nach oben.',a=['h5a5']),
 dict(q='Der Turm h5 sperrt die fünfte Reihe. Gib mit dem anderen auf der sechsten Schach.',m=['g4g6'],ok='Der König muss nach oben, denn unten ist alles gesperrt.',nx='Der Turm g4 geht zwei Felder nach oben.'),
 dict(f='8/8/3k2R1/7R/8/8/8/6K1 b - - 0 1',v='d6d7',q='Nächste Stufe.',m=['h5h7'],ok='Jetzt bleibt nur noch der Rand.',nx='Der Turm auf g6 bleibt stehen und sperrt. Der andere gibt Schach.'),
 dict(f='8/3k3R/6R1/8/8/8/8/6K1 b - - 0 1',v='d7e8',q='Letzte Stufe: matt.',m=['matt'],ok='So geht das jedes Mal, egal wo der König steht.',nx='Der Turm auf h7 sperrt. Der andere geht ganz nach oben.'),
 dict(f='8/8/6k1/7R/R7/8/8/6K1 w - - 0 1',q='Der König greift einen Turm an. Bring ihn auf der gleichen Reihe weit weg.',m=['h5b5','h5a5','h5c5','h5d5'],ok='Der Turm sperrt weiter, und der König braucht lange, um ihn wieder zu erreichen.',nx='Bleib auf der fünften Reihe und geh auf die andere Brettseite.'),
 dict(z=1,u='e:tt',t='Merke: Ein Turm sperrt, der andere gibt Schach. Kommt der König zu nah, wechsle auf die andere Seite. Probier es jetzt aus.')]),
('dmatt','Matt mit der Dame',[
 dict(f='8/8/8/4k3/8/8/8/3QK3 w - - 0 1',t='Die Dame allein setzt nicht matt, dein König muss helfen. Der Plan: erst den Gegner an den Rand drängen, dann deinen König holen, dann matt.'),
 dict(q='Der Trick: Stell die Dame einen Springerzug vom König entfernt auf, etwa nach d3.',m=['d1d3','d1f3','d1g4','d1d7'],ok='So nimmt sie ihm viele Felder, ohne dass er sie angreifen kann.',nx='Denk dir einen Springer auf e5. Auf eines seiner Felder gehört die Dame.'),
 dict(f='8/8/8/4k3/8/3Q4/8/4K3 b - - 0 1',v='e5f4',q='Der König ist nach f4 gegangen. Folge ihm mit demselben Trick, einen Schritt nach rechts unten.',m=['d3e2'],ok='Du machst seine Schritte einfach nach. Sein Käfig wird dabei immer kleiner.',nx='Der König ging schräg nach rechts unten. Mach mit der Dame dasselbe.'),
 dict(f='7k/4Q3/8/8/8/5K2/8/8 w - - 0 1',q='Er sitzt in der Ecke. Jetzt bleibt die Dame stehen. Wer muss kommen?',m=['f3g4','f3f4'],ok='Dein König läuft heran. Der Gegner kann nur zwischen g8 und h8 pendeln.',no=dict(e7f7='Patt! Schwarz hätte kein Feld mehr. Lass ihm Luft, bis dein König da ist.'),nx='Bring deinen König näher, ohne Umwege.'),
 dict(f='7k/4Q3/6K1/8/8/8/8/8 w - - 0 1',q='Der König ist da. Setze matt.',m=['matt'],ok='Rand, König, matt: Diese Reihenfolge klappt immer.',nx='Noch kein Matt. Gib Schach auf der achten Reihe oder direkt vor dem König.'),
 dict(z=1,u='e:d',t='Merke: Mit Springerabstand an den Rand, dann den König holen, dann matt. Pass in der Ecke auf Patt auf.')]),
('tmatt','Matt mit dem Turm',[
 dict(f='3k4/8/3K4/8/8/8/8/7R w - - 0 1',t='So sieht das Ziel aus: Die Könige stehen sich gegenüber. Deiner nimmt die drei Felder vor dem Gegner, und der Turm schlägt am Rand zu.',h=['c7','d7','e7']),
 dict(q='Setze matt.',m=['matt'],ok='Dieses Bild solltest du dir einprägen.',nx='Der Turm muss auf die achte Reihe.'),
 dict(f='8/8/8/4k3/8/3K4/8/7R w - - 0 1',q='Dafür muss der König erst an den Rand. Sperre ihm mit dem Turm die vierte Reihe.',m=['h1h4'],ok='Der König kommt nicht mehr nach unten. Jede gesperrte Reihe macht seinen Käfig kleiner.',nx='Der Turm bleibt auf der h-Linie und geht auf die vierte Reihe.'),
 dict(f='4k3/R7/3K4/8/8/8/8/8 w - - 0 1',q='Die Könige stehen noch versetzt. Warte mit einem kurzen Turmzug auf der siebten Reihe.',m=['a7b7','a7c7','a7h7'],ok='Ein Wartezug! Jetzt muss der Gegner ziehen und seine Stellung verschlechtern.',nx='Der Turm soll auf der siebten Reihe bleiben und nicht neben dem König landen.'),
 dict(f='4k3/1R6/3K4/8/8/8/8/8 b - - 0 1',v='e8d8',q='Er steht dir direkt gegenüber. Was jetzt?',m=['matt'],ok='Genau das Bild vom Anfang.',nx='Der Turm geht auf die achte Reihe.'),
 dict(z=1,u='e:t',t='Merke: Reihe sperren, Könige gegenüberstellen, Schach am Rand. Passt es nicht, mach einen Wartezug mit dem Turm.')]),
('erstickt','Ersticktes Matt',[
 dict(f='6rk/5Npp/8/8/8/8/5PPP/6K1 b - - 0 1',o=1,t='Das vielleicht schönste Matt: Der Springer gibt Schach, und der König ist rundum von eigenen Figuren eingemauert. Er erstickt.',h=['g8','g7','h7']),
 dict(f='5r1k/6pp/7N/q7/2Q5/8/5PPP/6K1 w - - 0 1',q='Hier fehlt noch eine Mauer auf g8. Zwinge Schwarz, sie selbst zu bauen.',m=['c4g8'],ok='Der König darf nicht schlagen, weil der Springer g8 deckt. Also muss der Turm.',nx='Opfere deine wertvollste Figur auf g8.'),
 dict(f='5rQk/6pp/7N/q7/8/8/5PPP/6K1 b - - 0 1',v='f8g8',q='Und nun der Schlusszug.',m=['matt'],ok='Dame geopfert, mit dem Springer mattgesetzt. Diese Kombination ist über 500 Jahre alt.',nx='Der Springer zieht und gibt Schach.'),
 dict(z=1,u='matt2',t='Merke: Kann der König sich nicht rühren, genügt ein Springerschach. Prüfe dann auch Opfer, die ihn weiter einsperren.')])])]
e=ce.SimpleEngine.popen_uci('/usr/games/stockfish'); n=0
for kap,L in K:
    for id,ti,ss in L:
        f=None
        for j,s in enumerate(ss):
            w=f'{id}.{j+1}'
            if 'f' not in s and j and 'v' in ss[j-1]: s['f']=f
            f=s.get('f',f); b=chess.Board(f)
            if 'v' in s: assert b.is_valid(),w; assert chess.Move.from_uci(s['v']) in b.legal_moves,w; b.push_uci(s['v']); f=b.fen()
            assert b.is_valid(),w
            assert 't' in s or ('q' in s and 'ok' in s and 'nx' in s),w
            for x in s.get('no',{}):
                if len(x)>3: assert chess.Move.from_uci(x) in b.legal_moves,(w,x)
            if 'm' in s:
                n+=1; r=e.analyse(b,ce.Limit(depth=16),multipv=4); top=[(b.san(x['pv'][0]),str(x['score'].pov(b.turn))) for x in r]
                if s['m']==['matt']: M=[b.san(m) for m in b.legal_moves if (b.push(m),b.is_checkmate(),b.pop())[1]]; assert M,w; print(w,'MATT',M)
                else:
                    for u in s['m']:
                        m=chess.Move.from_uci(u); assert m in b.legal_moves,(w,u)
                        v=e.analyse(b,ce.Limit(depth=16),root_moves=[m])['score'].pov(b.turn); gut=top[0][0]==b.san(m); print(w,b.san(m),v,'' if gut else '| beste: '+str(top))
            for x in [s.get(k,'') for k in('t','q','ok','nx')]+list(s.get('no',{}).values()):
                if len(x)>178: print('LANG',w,len(x))
e.quit()
b=chess.Board('k7/2Q5/8/8/8/8/8/2K5 b - - 0 1'); assert b.is_stalemate(); assert chess.Board('7k/5Q2/6K1/8/8/8/8/8 b - - 0 1').is_stalemate(); assert chess.Board('k7/1Q6/1K6/8/8/8/8/8 b - - 0 1').is_checkmate(); assert chess.Board('R5k1/5ppp/8/8/8/8/5PPP/6K1 b - - 0 1').is_checkmate()
b=chess.Board('7k/8/5K2/8/8/8/8/6Q1 w - - 0 1'); b.push_uci('g1g6'); assert b.is_stalemate()
b=chess.Board(SM); b.push_uci('g8f6'); b.push_uci('h5f7'); assert b.is_checkmate()
b=chess.Board('3r2k1/p4ppp/8/8/8/8/5PPP/R5K1 w - - 0 1'); b.push_uci('a1a7'); b.push_uci('d8d1'); assert b.is_checkmate()
b=chess.Board('6k1/5ppp/8/8/8/2N5/5PPP/3r2K1 w - - 0 1'); print('Auswege',[b.san(m) for m in b.legal_moves])
b=chess.Board('3r2k1/p4pp1/1pn4p/3b3n/8/8/5PPP/3QR1K1 w - - 0 1'); print('ungedeckt',[chess.square_name(q) for q,p in b.piece_map().items() if not p.color and p.piece_type!=6 and not b.attackers(False,q)])
json.dump([dict(k=k,l=[dict(id=i,n=t,s=s) for i,t,s in L]) for k,L in K],open('kurs.json','w'),ensure_ascii=False,indent=0)
print(sum(len(s) for k,L in K for *_,s in L),'Schritte')
