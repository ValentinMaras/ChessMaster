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
def N(z):
    b=chess.Board()
    for x in z.split(): b.push_san(x)
    return b.fen()
IT='e4 e5 Nf3 Nc6 Bc4'
K+=[('Eröffnung',[
('regeln','Drei Regeln für den Anfang',[
 dict(f=S0,t='Am Anfang hast du drei Aufgaben: das Zentrum besetzen, Figuren entwickeln und den König in Sicherheit bringen. Das Zentrum sind die vier markierten Felder.',h=['d4','e4','d5','e5']),
 dict(q='Besetze ein Zentrumsfeld mit einem Bauern.',m=['e2e4','d2d4'],ok='Damit öffnest du auch den Weg für Dame und Läufer.',nx='Zieh den Bauern vor König oder Dame zwei Felder vor.'),
 dict(f=N('e4'),v='e7e5',q='Schwarz macht es dir nach. Entwickle einen Springer und greife dabei e5 an.',m=['g1f3'],ok='Entwickeln und gleichzeitig drohen, das ist die beste Mischung.',no=dict(d1h5='Die Dame greift e5 an, wird aber bald selbst gejagt. Bring zuerst einen Springer.'),nx='Der Springer auf g1 hat ein gutes Feld in Richtung Mitte.'),
 dict(f=N('e4 e5 Nf3'),o=1,q='Warum gehört der Springer nach f3 und nicht an den Rand nach h3?',c=['Mehr Felder','Sicherer'],i=0,ok='Von f3 aus erreicht er acht Felder, von h3 nur vier. Ein Springer am Rand ist halb so stark.',nx='Zähle nach, wie viele Felder der Springer von f3 und von h3 aus erreicht.'),
 dict(f=N('e4 d5 exd5'),v='d8d5',q='Schwarz hat die Dame sehr früh herausgeholt. Entwickle eine Figur und greife sie an.',m=['b1c3'],ok='Die Dame muss noch einmal ziehen, und du hast einen Zug gewonnen.',nx='Von welchem Feld aus trifft ein Springer d5?'),
 dict(z=1,t='Merke: Zentrum, Figuren, Rochade. Zieh am Anfang jede Figur möglichst nur einmal und lass die Dame zu Hause.')]),
('ital','Die Italienische Eröffnung',[
 dict(f=N('e4 e5 Nf3 Nc6'),t='Diese Eröffnung kannst du sofort spielen. Sie ist über 400 Jahre alt und folgt genau den drei Regeln. Bisher geschah: e4 e5, Sf3 Sc6.'),
 dict(q='Stell den Läufer so auf, dass er auf f7 zielt.',m=['f1c4'],ok='Das ist die Italienische Eröffnung. f7 deckt nur der König.',no=dict(f1b5='Das ist die Spanische Eröffnung, auch sehr gut. Hier soll der Läufer aber auf f7 zielen.'),nx='Der Läufer von f1 soll auf die Diagonale nach f7.'),
 dict(f=N(IT),v='f8c5',q='Bereite mit einem kleinen Bauernzug den Vorstoß d4 vor.',m=['c2c3'],ok='Jetzt kann d4 kommen, und der c-Bauer nimmt notfalls zurück.',nx='Welcher Bauer deckt das Feld d4, wenn er ein Feld vorgeht?'),
 dict(f=N(IT+' Bc5 c3'),v='g8f6',q='Der Springer greift e4 an. Decke den Bauern ganz ruhig mit einem anderen.',m=['d2d3'],ok='Solide. Außerdem ist die Diagonale für den Läufer auf c1 offen.',no=dict(d2d4='Das geht auch und wird sehr scharf. Lerne zuerst den ruhigen Weg.'),nx='Ein Bauer deckt schräg nach vorn. Welcher erreicht e4?'),
 dict(f=N(IT+' Bc5 c3 Nf6 d3'),v='d7d6',q='Was fehlt noch zur dritten Regel?',m=['e1g1'],ok='Zentrum, Figuren, König: alles erledigt in sechs Zügen.',nx='Dein König steht noch in der Mitte.'),
 dict(z=1,u='partie',t='Merke: e4, Sf3, Lc4, c3, d3, Rochade. Danach folgen Te1 und der Springer von b1 über d2. Probier es in einer Partie.')]),
('london','Das Londoner System',[
 dict(f=N('d4'),o=1,t='Mit d4 gibt es einen Aufbau, der gegen fast alles passt: das Londoner System. Du musst wenig auswendig lernen, denn deine Züge bleiben meist gleich.'),
 dict(f=N('d4'),v='d7d5',q='Hol zuerst den Läufer heraus, und zwar nach f4.',m=['c1f4'],ok='Wichtig ist die Reihenfolge: Zöge vorher der e-Bauer nach e3, wäre der Läufer eingesperrt.',nx='Der Läufer steht auf c1 und hat freie Bahn.'),
 dict(f=N('d4 d5 Bf4'),v='g8f6',q='Jetzt darf der e-Bauer ein Feld vor.',m=['e2e3'],ok='Er stützt d4 und öffnet den Weg für den anderen Läufer.',nx='Zieh den e-Bauern nur ein Feld.'),
 dict(f=N('d4 d5 Bf4 Nf6 e3'),v='c7c5',q='Schwarz greift d4 an. Stütze ihn mit einem weiteren Bauern.',m=['c2c3'],ok='Nimmt Schwarz auf d4, nimmst du mit einem Bauern zurück.',nx='Der c-Bauer kann d4 decken.'),
 dict(f=N('d4 d5 Bf4 Nf6 e3 c5 c3'),v='b8c6',q='Entwickle einen Springer.',m=['g1f3','b1d2'],ok='Beide Springer gehören zum Aufbau: einer nach f3, der andere nach d2.',nx='Bring einen Springer in Richtung Mitte.'),
 dict(f=N('d4 d5 Bf4 Nf6 e3 c5 c3 Nc6 Nf3 e6'),t='Das ist dein Grundaufbau. Die drei Bauern bilden eine kleine Pyramide, die kaum zu knacken ist. Es folgen Sbd2, Ld3 und die Rochade.',h=['c3','d4','e3']),
 dict(z=1,u='partie',t='Merke: d4, Lf4, e3, c3, Sf3, Sbd2, Ld3, Rochade. Schau trotzdem bei jedem Zug, was der Gegner droht.')]),
('schwarz','Mit Schwarz spielen',[
 dict(f=N('e4'),t='Mit Schwarz ziehst du als Zweiter und musst erst einmal gleichziehen. Die drei Regeln gelten genauso. Fast immer beginnt Weiß mit e4 oder d4.'),
 dict(q='Antworte auf e4 klassisch: Besetze selbst ein Zentrumsfeld.',m=['e7e5'],ok='Beide haben jetzt einen Fuß im Zentrum.',no=dict(d7d5='Auch spielbar, aber nach dem Tausch muss deine Dame zu früh heraus.'),nx='Spiegle den Zug von Weiß.'),
 dict(f=N('e4 e5'),v='g1f3',q='Dein Bauer ist angegriffen. Decke ihn und entwickle dabei eine Figur.',m=['b8c6'],ok='Zwei Aufgaben in einem Zug.',no=dict(d7d6='Das deckt, sperrt aber den Läufer f8 ein. Besser deckt eine Figur.',d8e7='Die Dame deckt, steht aber dem Läufer im Weg.'),nx='Welcher Springer kann e5 decken?'),
 dict(f=N('e4 e5 Nf3 Nc6'),v='f1c4',q='Entwickle den Läufer aktiv.',m=['f8c5'],ok='Er zielt auf f2, den wunden Punkt von Weiß. Bald kannst du rochieren.',no=dict(g8f6='Auch gut, aber dann kann Weiß mit Sg5 sofort f7 angreifen. Dazu kommen wir gleich.'),nx='Spiegle den weißen Läufer.'),
 dict(f=S0,v='d2d4',q='Jetzt gegen d4: Verhindere, dass Weiß auch noch e4 spielt.',m=['d7d5'],ok='Der Bauer kontrolliert e4.',no=dict(g8f6='Das verhindert e4 ebenfalls und ist sehr gut. Hier üben wir den Bauernzug.'),nx='Welcher Bauer kontrolliert von d5 aus das Feld e4?'),
 dict(f=N('d4 d5'),v='c2c4',q='Das Damengambit: Weiß bietet einen Bauern an. Stütze lieber d5 mit einem Bauern.',m=['e7e6','c7c6'],ok='Schlägt Weiß auf d5, nimmst du mit dem Bauern zurück und behältst das Zentrum.',no=dict(d5c4='Das darfst du nehmen, aber behalten kannst du den Bauern meist nicht, und das Zentrum ist weg.'),nx='Der e-Bauer oder der c-Bauer kann d5 decken.'),
 dict(z=1,u='partie',t='Merke: Gegen e4 spielst du e5 und Sc6, gegen d4 spielst du d5 und e6. Danach entwickeln und rochieren.')]),
('fallen','Fallen in der Eröffnung',[
 dict(f=N('f3 e5'),v='g2g4',q='Weiß hat seinen König entblößt. Finde das schnellste Matt im Schach.',m=['matt'],ok='Das Narrenmatt, nach nur zwei Zügen. Deshalb zieht man den f-Bauern am Anfang nicht.',nx='Die Diagonale von h4 nach e1 ist offen.'),
 dict(f=N(IT+' Nf6'),v='f3g5',q='Springer und Läufer zielen auf f7. Sperre den Läufer mit einem Zentrumsbauern aus.',m=['d7d5'],ok='Der sicherste Weg. Auf f7 droht sonst ein Doppelangriff auf Dame und Turm.',nx='Welcher Bauer stellt sich dem Läufer in den Weg?'),
 dict(f=N(IT+' Nf6 Ng5 d5'),v='e4d5',q='Vorsicht, nicht sofort zurückschlagen! Greife den Läufer an.',m=['c6a5'],ok='Eine Ausnahme von der Randregel: Der Läufer muss weichen, und du bekommst gutes Spiel.',no=dict(f6d5='Dann opfert Weiß auf f7 den Springer und zieht deinen König ins Freie. Sehr gefährlich.'),nx='Der Springer auf c6 kann den Läufer von der Seite angreifen.'),
 dict(f=N('e4 e5 Nf3 Nf6 Nxe5 Nxe4 Qe2'),v='e4f6',q='Jetzt du mit Weiß. Schwarz ist in eine Falle gelaufen. Denk an den Abzug!',m=['e5c6'],ok='Abzugsschach durch die Dame, und der Springer nimmt die schwarze Dame aufs Korn.',nx='Zieh den Springer so weg, dass er die Dame auf d8 angreift.'),
 dict(z=1,t='Merke: Bevor du in der Eröffnung einen Bauern mitnimmst, prüfe Schachs auf der e-Linie und Angriffe auf f7 oder f2.')])]),
('Einen Plan finden',[
('aktiv','Aktive Figuren',[
 dict(f='6k1/1b3ppp/1p2p3/3p4/3P4/4P3/1B3PPP/N5K1 w - - 0 1',t='Oft gibt es nichts zu schlagen und nichts abzuwehren. Dann hilft eine einfache Frage: Welche meiner Figuren steht am schlechtesten? Die verbesserst du.'),
 dict(q='Welche weiße Figur steht hier am schlechtesten? Tippe darauf.',s=['a1'],ok='In der Ecke erreicht der Springer nur zwei Felder.',nx='Welche Figur ist am weitesten vom Geschehen entfernt?'),
 dict(q='Hol ihn zurück ins Spiel.',m=['a1b3','a1c2'],ok='Schon viel besser. Zwei oder drei solche Züge verändern eine ganze Partie.',nx='Zieh den Springer aus der Ecke.'),
 dict(f='r4rk1/ppp2ppp/2n1bn2/3p4/3P4/2NB1N2/PPP2PPP/R4RK1 w - - 0 1',q='Türme brauchen offene Linien. Stell einen auf die Linie ohne Bauern.',m=['f1e1','a1e1'],ok='Auf der e-Linie steht kein Bauer mehr. Von hier aus kann der Turm eindringen.',nx='Auf welcher Linie steht gar kein Bauer?'),
 dict(f='6k1/pp3pp1/7p/8/8/7P/PP3PP1/3R2K1 w - - 0 1',q='Der beste Platz für einen Turm ist die siebte Reihe. Dring ein.',m=['d1d7'],ok='Dort greift er die Bauern von der Seite an und engt den König ein.',nx='Die d-Linie ist frei bis nach d7.'),
 dict(z=1,t='Merke: Kein klarer Plan? Verbessere deine schlechteste Figur. Türme gehören auf offene Linien und auf die siebte Reihe.')]),
('felder','Starke und schwache Felder',[
 dict(f='r4rk1/pp3ppp/3p4/2p1p3/4P3/2NP4/PPP2PPP/R4RK1 w - - 0 1',t='Bauern können nicht zurück. Hier sind die schwarzen Bauern auf c5 und e5 schon vorbeigezogen. Dahinter bleibt ein Feld, das kein Bauer mehr bewachen kann.',h=['c5','e5']),
 dict(q='Welches Feld direkt vor dem Bauern d6 ist das? Tippe darauf.',s=['d5'],ok='Ein schwaches Feld für Schwarz und ein starkes für dich.',nx='Es liegt genau zwischen den Bauern c5 und e5.'),
 dict(q='Setz deinen Springer darauf.',m=['c3d5'],ok='Hier heißt er Vorposten. Kein Bauer kann ihn vertreiben, und er drückt auf die ganze Stellung.',nx='Vom Feld c3 aus ist es nur ein Sprung.'),
 dict(f='6k1/1b3ppp/p3p3/1p1p4/3P4/2N1P3/PP3PPP/6K1 w - - 0 1',q='Der schwarze Läufer zieht auf weißen Feldern. Dort stehen auch seine Bauern. Ist er gut oder schlecht?',c=['Gut','Schlecht'],i=1,ok='Die eigenen Bauern versperren ihm den Weg. So einen Läufer nennt man schlecht.',nx='Wie weit kommt der Läufer auf b7, bevor er an einen eigenen Bauern stößt?'),
 dict(z=1,t='Merke: Springer auf Felder, die kein Bauer angreifen kann. Und stell deine Bauern nicht auf die Farbe deines eigenen Läufers.')]),
('struktur','Bauernstruktur',[
 dict(f='6k1/pp3ppp/2p5/8/8/2P5/P1P2PPP/6K1 w - - 0 1',t='Die Bauern sind das Skelett der Stellung. Hier stehen zwei weiße hintereinander, ein Doppelbauer. Sie können sich nicht gegenseitig decken und sind meist schwach.',h=['c2','c3']),
 dict(f='6k1/pp3ppp/4p3/8/3P4/8/PP3PPP/6K1 w - - 0 1',q='Welcher weiße Bauer hat auf beiden Nachbarlinien keinen Kollegen? Tippe darauf.',s=['d4'],ok='Ein Isolani, ein vereinzelter Bauer. Ihn kann nur eine Figur decken, nie ein Bauer.',nx='Prüfe jeden Bauern: Steht links oder rechts daneben auf der Linie noch einer?'),
 dict(f='6k1/pp3ppp/4pn2/8/3P4/5N2/PP3PPP/6K1 b - - 0 1',q='Du hast Schwarz. Halte den Isolani auf: Stell deinen Springer direkt davor.',m=['f6d5'],ok='Der Bauer sitzt fest, und dein Springer steht dort wunderbar.',nx='Das Feld vor dem Bauern d4 ist d5.'),
 dict(f='6k1/5ppp/8/1P6/8/8/5PPP/6K1 w - - 0 1',q='Welchen weißen Bauern kann kein schwarzer Bauer mehr aufhalten? Tippe darauf.',s=['b5'],ok='Das ist ein Freibauer, der wertvollste Bauer auf dem Brett.',nx='Suche den Bauern, der keinen Gegner vor sich oder schräg vor sich hat.'),
 dict(q='Freibauern wollen laufen.',m=['b5b6'],ok='Der König ist zu weit weg. In zwei Zügen hast du eine Dame.',nx='Zieh den Freibauern vor.'),
 dict(z=1,t='Merke: Doppelbauern und Isolani vermeiden, Freibauern schaffen. Gefährliche Bauern blockierst du mit dem Springer.')]),
('angriff','Den König angreifen',[
 dict(f='r4rk1/ppp2ppp/2n5/3p4/8/2PB4/PPQ2PPP/R4RK1 w - - 0 1',t='Ein Angriff gelingt, wenn du dort mehr Figuren hast als der Gegner Verteidiger. Dame und Läufer auf einer Diagonale sind ein starkes Gespann.',a=['c2h7']),
 dict(q='Welchen Bauern vor dem König deckt nur der König selbst, während du ihn doppelt angreifst?',s=['h7'],ok='Zwei Angreifer gegen einen Verteidiger.',nx='Folge der Diagonale von Dame und Läufer.'),
 dict(q='Schlage zu.',m=['d3h7'],ok='Ein Bauer gewonnen, und der König steht offener. Er darf nicht schlagen, weil die Dame deckt.',nx='Der Läufer steht vorn, er schlägt zuerst.'),
 dict(f='5rk1/5ppp/8/8/8/2PB3Q/5PPP/6K1 w - - 0 1',q='Hier zielen beide von verschiedenen Seiten auf h7. Beende die Partie.',m=['matt'],ok='Die Dame schlägt, der Läufer deckt. Dieses Mattbild kommt ständig vor.',nx='Die Dame soll schlagen, gedeckt vom Läufer.'),
 dict(f='r4rk1/ppp2ppp/2np1n2/4p3/4P3/2NP1N2/PPPQ1PPP/2KR3R w - - 0 1',q='Die Könige stehen auf verschiedenen Seiten. Mit welchen Bauern stürmst du?',c=['Vor meinem König','Vor seinem König'],i=1,ok='g- und h-Bauer reißen seine Deckung auf, während die Bauern vor deinem König stehen bleiben.',nx='Welche Bauern beschützen deinen eigenen König?'),
 dict(z=1,u='matt2',t='Merke: Erst Figuren heranbringen, dann Linien öffnen, dann zuschlagen. Greife nie nur mit einer Figur an.')])]),
('Endspiel',[
('koenig','Der König wird aktiv',[
 dict(f='6k1/5ppp/8/8/8/8/5PPP/6K1 w - - 0 1',t='Sind die Damen vom Brett, droht kaum noch Matt. Dann wird der König selbst zur starken Figur, etwa so viel wert wie ein Läufer. Verstecken ist jetzt falsch.'),
 dict(q='Mach dich mit dem König auf den Weg zur Mitte.',m=['g1f1'],ok='Wer seinen König schneller in die Mitte bringt, hat oft schon halb gewonnen.',nx='Der Weg zur Mitte führt über f1.'),
 dict(f='8/4k3/8/8/4K3/8/4P3/8 w - - 0 1',q='Stell dich dem Gegner so gegenüber, dass genau ein Feld dazwischen liegt.',m=['e4e5'],ok='Das ist die Opposition. Schwarz ist am Zug und muss dir Platz machen.',nx='Dein König bleibt auf der e-Linie und geht einen Schritt vor.'),
 dict(f='8/4k3/8/4K3/8/8/4P3/8 b - - 0 1',v='e7d7',q='Er weicht nach links aus. Geh auf der anderen Seite vorbei nach vorn.',m=['e5f6'],ok='Dein König räumt dem Bauern den Weg frei. Der Bauer selbst kommt erst danach.',nx='Links steht der Gegner. Rechts vorn ist frei.'),
 dict(z=1,u='e:o',t='Merke: Im Endspiel geht der König in die Mitte. Erst der König nach vorn, dann der Bauer.')]),
('quadrat','Die Quadratregel',[
 dict(f='8/8/8/5k2/P7/8/8/7K w - - 0 1',t='Läuft ein Bauer allein, musst du nicht Zug für Zug rechnen. Denk dir ein Quadrat vom Bauern bis zur letzten Reihe. Seine Ecken sind markiert.',h=['a4','a8','e8','e4']),
 dict(q='Weiß ist am Zug und zieht den Bauern. Holt der schwarze König ihn noch ein?',c=['Ja','Nein'],i=1,ok='Er steht außerhalb, und mit jedem Bauernzug schrumpft das Quadrat weiter.',nx='Steht der König auf f5 innerhalb der vier markierten Ecken?'),
 dict(q='Dann lauf los.',m=['a4a5'],ok='Jeder andere Zug hätte den Gewinn verschenkt.',nx='Jetzt zählt Tempo: Der Bauer muss ziehen.'),
 dict(f='8/8/8/P4k2/8/8/8/7K b - - 0 1',v='f5e6',q='Weiter so.',m=['a5a6'],ok='Der König kommt einen Zug zu spät.',nx='Nicht anhalten.'),
 dict(f='8/8/8/4k3/P7/8/8/7K b - - 0 1',o=1,q='Und wenn der König auf e5 stünde und am Zug wäre?',c=['Er holt ihn','Zu spät'],i=0,ok='Dann steht er im Quadrat und fängt den Bauern gerade noch ab.',nx='Das Quadrat reicht von der a-Linie bis zur e-Linie.'),
 dict(z=1,u='e:q',t='Merke: Steht der König im Quadrat oder kann er hineinziehen, holt er den Bauern ein. Sonst nicht.')]),
('bruch','Der Bauerndurchbruch',[
 dict(f='6k1/ppp5/8/PPP5/8/8/8/6K1 w - - 0 1',t='Drei gegen drei, alles scheint blockiert. Trotzdem gewinnt Weiß mit einem Trick, der jeden überrascht, der ihn nicht kennt: Du opferst zwei Bauern.'),
 dict(q='Beginne mit dem mittleren Bauern.',m=['b5b6'],ok='Er greift zwei Bauern an, Schwarz muss schlagen.',nx='Der Bauer in der Mitte geht einen Schritt vor.'),
 dict(f='6k1/ppp5/1P6/P1P5/8/8/8/6K1 b - - 0 1',v='a7b6',q='Schwarz schlug mit dem a-Bauern. Opfere jetzt den nächsten.',m=['c5c6'],ok='So lockst du den b-Bauern weg, der deinem a-Bauern im Weg steht.',no=dict(a5b6='Dann schlägt Schwarz zurück und alles ist verpufft.'),nx='Der c-Bauer soll den b-Bauern weglocken.'),
 dict(f='6k1/1pp5/1pP5/P7/8/8/8/6K1 b - - 0 1',v='b7c6',q='Der Weg ist frei!',m=['a5a6'],ok='Kein Bauer hält ihn mehr auf, und der König ist zu weit weg.',nx='Dein a-Bauer hat freie Bahn, wenn er einfach weiterläuft.'),
 dict(z=1,t='Merke: Im Bauernendspiel zählt nicht die Anzahl, sondern wer zuerst eine Dame bekommt. Prüfe deshalb auch Opfer.')]),
('turmend','Turmendspiele',[
 dict(f='r5k1/5pp1/7p/8/P7/7P/5PP1/3R2K1 w - - 0 1',t='Turmendspiele sind die häufigsten Endspiele. Die wichtigste Regel: Türme gehören hinter die Freibauern, hinter die eigenen und hinter die des Gegners.',h=['a4']),
 dict(q='Stell deinen Turm hinter den Freibauern.',m=['d1a1'],ok='Mit jedem Schritt des Bauern bekommt dein Turm mehr Platz und der schwarze weniger.',nx='Der Turm gehört auf die a-Linie, unter den Bauern.'),
 dict(f='3K4/3P2k1/8/8/8/8/2r5/5R2 w - - 0 1',q='Dein König kommt nicht heraus, ohne Schachs zu bekommen. Bereite eine Brücke vor: Turm auf die vierte Reihe.',m=['f1f4'],ok='Das ist die Lucena-Stellung. Von der vierten Reihe aus kann der Turm später dazwischengehen.',nx='Bleib auf der f-Linie und geh auf die vierte Reihe.'),
 dict(f='8/3P2k1/8/3K4/5R2/8/8/3r4 w - - 0 1',q='Der König ist herausgelaufen und steht im Schach. Bau die Brücke.',m=['f4d4'],ok='Keine Schachs mehr, der Bauer wird zur Dame.',nx='Stell den Turm zwischen deinen König und den schwarzen Turm.'),
 dict(f='4k3/7R/r7/3KP3/8/8/8/8 w - - 0 1',v='e5e6',q='Nun verteidigst du mit Schwarz. Der Bauer ist auf die sechste Reihe gezogen. Geh mit dem Turm ganz nach hinten.',m=['a6a1'],ok='Jetzt gibst du endlos Schach von hinten, und der König findet kein Versteck. Remis.',nx='Der Turm soll auf der a-Linie bis zur ersten Reihe zurück.'),
 dict(z=1,u='e:lu',t='Merke: Türme hinter die Freibauern. Zum Gewinnen hilft die Brücke, zum Retten das Dauerschach von hinten.')])])]
SP='e4 e5 Nf3 Nc6 Bb5'
K+=[('Taktik II',[
('verteid','Den Verteidiger beseitigen',[
 dict(f='5rk1/pp3pp1/5n1p/3b2B1/8/7P/PP3PP1/3RN1K1 w - - 0 1',t='Dein Turm greift den Läufer auf d5 an, aber der ist gedeckt. Statt aufzugeben, stellst du die nächste Frage: Wer deckt ihn, und kann ich den loswerden?',a=['d1d5']),
 dict(q='Welche schwarze Figur beschützt den Läufer d5? Tippe darauf.',s=['f6'],ok='Alles hängt an diesem einen Springer.',nx='Prüfe, welche Figur nach einem Schlag auf d5 zurücknehmen könnte.'),
 dict(q='Dann muss er weg.',m=['g5f6'],ok='Läufer gegen Springer, das ist erst einmal nur ein Tausch.',no=dict(d1d5='Zu früh! Der Springer schlägt zurück, und du verlierst den Turm für den Läufer.'),nx='Dein Läufer auf g5 kann den Springer schlagen.'),
 dict(f='5rk1/pp3pp1/5B1p/3b4/8/7P/PP3PP1/3RN1K1 b - - 0 1',v='g7f6',q='Und jetzt?',m=['d1d5'],ok='Der Läufer steht ohne Schutz da. Du hast eine ganze Figur gewonnen.',nx='Der Läufer auf d5 hat keinen Beschützer mehr.'),
 dict(f='6k1/pp3pp1/2n4p/4b3/1P6/7P/P4PP1/4R1K1 w - - 0 1',q='Man kann einen Verteidiger auch verjagen. Wer deckt e5, und wer kann ihn angreifen?',m=['b4b5'],ok='Springer und Läufer sind jetzt beide bedroht. Eine Figur geht verloren.',no=dict(e1e5='Der Springer c6 schlägt zurück. Vertreibe ihn zuerst.'),nx='Ein Bauer kann den Springer auf c6 angreifen.'),
 dict(z=1,u='gewinn',t='Merke: Ist das Ziel gedeckt, greif den Beschützer an. Schlagen, verjagen oder fesseln, alles hilft.')]),
('ablenk','Ablenken und Hinlenken',[
 dict(f='4r1k1/5qp1/8/8/8/1Q6/5PP1/6KR w - - 0 1',t='Manchmal zwingst du eine Figur, ihren Posten zu verlassen. Das heißt Ablenkung. Hier ist der König selbst der einzige Beschützer seiner Dame.',a=['g8f7']),
 dict(q='Lenke den König mit einem Schach ab.',m=['h1h8'],ok='Der König muss schlagen und lässt die Dame allein.',no=dict(b3f7='Dann nimmt der König zurück, und es ist nur ein Damentausch.'),nx='Dein Turm hat auf der h-Linie freie Bahn.'),
 dict(f='4r1kR/5qp1/8/8/8/1Q6/5PP1/6K1 b - - 0 1',v='g8h8',q='Greif zu.',m=['b3f7'],ok='Dame für Turm, 9 gegen 5.',nx='Wer beschützt jetzt noch die Dame auf f7?'),
 dict(f='R7/3q1pk1/6pp/8/4N3/7P/5PP1/6K1 w - - 0 1',q='Die Hinlenkung zieht eine Figur auf ein schlechtes Feld. Opfere so, dass danach eine Gabel möglich ist.',m=['a8g8'],ok='Auf g8 steht der König genau richtig, für dich.',nx='Von f6 aus trifft der Springer d7 und g8. Wie kommt der König nach g8?'),
 dict(f='6R1/3q1pk1/6pp/8/4N3/7P/5PP1/6K1 b - - 0 1',v='g7g8',q='Jetzt die Gabel.',m=['e4f6'],ok='König und Dame. Den Turm hast du gegeben, die Dame bekommst du.',nx='Dein Springer springt nach f6.'),
 dict(z=1,t='Merke: Ablenken zieht einen Verteidiger weg, Hinlenken zieht ein Opfer auf das falsche Feld. Beides beginnt oft mit einem Schach.')]),
('ueberl','Überlastete Figuren',[
 dict(f='3q2k1/5ppp/8/3n4/8/7P/3R1PP1/4R1K1 w - - 0 1',t='Eine Figur mit zwei Aufgaben ist überlastet. Zwingst du sie, die eine zu erfüllen, bleibt die andere liegen.'),
 dict(q='Welche schwarze Figur muss hier d5 und e8 zugleich bewachen? Tippe darauf.',s=['d8'],ok='Sie deckt den Springer und schützt die Grundreihe vor dem Matt.',nx='Wer verhindert, dass dein Turm auf e8 matt setzt?'),
 dict(q='Nutze das aus.',m=['d2d5'],ok='Ein Springer ist schon gewonnen. Schlägt die Dame zurück, kommt es noch schlimmer.',nx='Schlage die Figur, die nur die Dame deckt.'),
 dict(f='3q2k1/5ppp/8/3R4/8/7P/5PP1/4R1K1 b - - 0 1',v='d8d5',q='Die Dame hat zurückgeschlagen. Bestrafe es.',m=['matt'],ok='Sie konnte nicht beides.',nx='Die Grundreihe ist jetzt unbewacht.'),
 dict(f='3r2k1/5ppp/8/8/3b4/7P/3R1PP1/2R3K1 w - - 0 1',q='Dasselbe Prinzip mit einem Turm. Welcher Schlag gewinnt?',m=['d2d4'],ok='Schlägt der Turm zurück, dringst du auf c8 ein und setzt gleich darauf matt.',nx='Der Turm d8 deckt den Läufer und die Grundreihe.'),
 dict(z=1,u='grundreihe',t='Merke: Suche Figuren, die zwei Dinge gleichzeitig bewachen. Dann nimm eines davon.')]),
('zwischen','Der Zwischenzug',[
 dict(f='4r1k1/5pp1/7p/8/1b6/2N4P/1P3PP1/4R1K1 w - - 0 1',t='Die meisten schlagen automatisch zurück. Oft gibt es aber einen besseren Zug dazwischen, meist ein Schach. Gleich schlägt Schwarz deinen Springer auf c3.',a=['b4c3']),
 dict(f='4r1k1/5pp1/7p/8/1b6/2N4P/1P3PP1/4R1K1 b - - 0 1',v='b4c3',q='Nicht sofort zurückschlagen! Was geht vorher?',m=['e1e8'],ok='Mit Schach! Schwarz muss reagieren, und der Läufer hängt immer noch.',no=dict(b2c3='Dann schlägt Schwarz deinen Turm auf e1. Schau dir die e-Linie an.'),nx='Suche ein Schach, das gleich etwas schlägt.'),
 dict(f='4R1k1/5pp1/7p/8/8/2b4P/1P3PP1/6K1 b - - 0 1',v='g8h7',q='Jetzt ist der richtige Moment.',m=['b2c3'],ok='Ein ganzer Turm mehr, nur wegen der Reihenfolge.',nx='Der Läufer auf c3 wartet noch.'),
 dict(q='Welche Züge eignen sich am besten als Zwischenzug?',c=['Schachs','Ruhige Züge'],i=0,ok='Auf ein Schach muss der Gegner antworten. So behältst du das Heft in der Hand.',nx='Bei welchem Zug hat der Gegner keine freie Wahl?'),
 dict(z=1,t='Merke: Vor jedem Zurückschlagen eine Sekunde warten. Gibt es ein Schach oder einen größeren Schlag dazwischen?')]),
('rechnen','Varianten berechnen',[
 dict(f='r5rk/5p1p/5R2/4B3/8/8/7P/7K w - - 0 1',t='Rechnen heißt: Ich ziehe, er antwortet, ich ziehe. Fang mit Zügen an, die ihm kaum Wahl lassen. Hier ist es matt in drei, und Schwarz hat kaum Auswahl.'),
 dict(q='Der Läufer zielt auf den König, dein Turm steht im Weg. Zieh ihn mit Abzugsschach auf das beste Feld.',m=['f6a6'],ok='Schach vom Läufer, und der Turm greift a8 an. Am längsten hält f6.',nx='Der Turm soll dabei auch noch den Turm auf a8 ins Visier nehmen.'),
 dict(f='r5rk/5p1p/R7/4B3/8/8/7P/7K b - - 0 1',v='f7f6',q='Bleib bei Zügen, die zwingen.',m=['e5f6'],ok='Wieder Schach. Jetzt bleibt nur Tg7.',no=dict(a6a8='Der andere Turm schlägt zurück. Halte lieber den Druck aufrecht.'),nx='Der Läufer kann mit Schach schlagen.'),
 dict(f='r5rk/7p/R4B2/8/8/8/7P/7K b - - 0 1',v='g8g7',q='Und der letzte Zug.',m=['matt'],ok='Drei Züge tief gerechnet. Das geht, weil jeder Zug ein Schach war.',nx='Der Turm g7 ist gefesselt. Was steht noch auf der a-Linie?'),
 dict(z=1,u='matt3',t='Merke: Prüfe zuerst Schachs, dann Schlagzüge, dann Drohungen. Stell dir nach jedem Zug die neue Stellung genau vor.')])]),
('Berühmte Mattbilder',[
('oper','Das Opernmatt',[
 dict(f='1n1Rkb1r/p4ppp/4q3/4p1B1/4P3/8/PPP2PPP/2K5 b - - 0 1',o=1,t='Paul Morphy setzte so 1858 in der Pariser Oper matt, während die Vorstellung lief. Der Turm steht direkt vor dem König, der Läufer deckt ihn.',a=['g5d8']),
 dict(f='4kb1r/p2n1ppp/4q3/4p1B1/4P3/1Q6/PPP2PPP/2KR4 w - - 0 1',q='Zwei Züge vorher. Der Springer d7 versperrt die Linie. Lenke ihn mit einem Damenopfer weg.',m=['b3b8'],ok='Der Springer muss schlagen und öffnet die d-Linie.',nx='Gib auf der achten Reihe Schach, auch wenn die Dame verloren geht.'),
 dict(f='1Q2kb1r/p2n1ppp/4q3/4p1B1/4P3/8/PPP2PPP/2KR4 b - - 0 1',v='d7b8',q='Vollende es wie Morphy.',m=['matt'],ok='Eine der berühmtesten Partien aller Zeiten, nach nur 17 Zügen vorbei.',nx='Die d-Linie ist offen, und der Läufer bewacht d8.'),
 dict(z=1,u='matt2',t='Merke: Ein König in der Mitte, eine offene Linie und ein Läufer, der das Feld davor bewacht. Entwicklung schlägt Material.')]),
('arab','Das Arabische Matt',[
 dict(f='7k/7R/5N2/8/8/8/5PPP/6K1 b - - 0 1',o=1,t='Eines der ältesten bekannten Mattbilder. Der Springer deckt den Turm und nimmt dem König zugleich das Feld g8. In der Ecke reicht das.',a=['f6h7'],h=['g8']),
 dict(f='7k/R7/5N2/8/8/8/5PPP/6K1 w - - 0 1',q='Setze matt.',m=['matt'],ok='Turm und Springer allein genügen, wenn der König in der Ecke steht.',nx='Der Turm bleibt auf der siebten Reihe.'),
 dict(f='5bk1/R7/8/3N4/8/8/5PPP/6K1 w - - 0 1',q='Hier fehlt noch ein Schritt. Treibe den König in die Ecke.',m=['d5f6'],ok='Der König hat nur noch h8.',nx='Der Springer gehört nach f6, und zwar mit Schach.'),
 dict(f='5bk1/R7/5N2/8/8/8/5PPP/6K1 b - - 0 1',v='g8h8',q='Du kennst das Bild.',m=['matt'],ok='Muster erkennen geht schneller als rechnen.',nx='Turm auf die h-Linie, gedeckt vom Springer.'),
 dict(z=1,u='matt1',t='Merke: Springer auf f6 und Turm auf der siebten Reihe, da ist oft ein Matt auf h7 drin.')]),
('boden','Das Matt der zwei Läufer',[
 dict(f='2kr4/p2n1ppp/B1p5/8/5B2/8/PPP2PPP/6K1 b - - 0 1',o=1,t='Zwei Läufer kreuzen ihre Diagonalen wie Scheinwerfer. Der lang rochierte König ist zwischen eigenen Figuren gefangen. Das heißt Bodens Matt.',a=['a6c8','f4b8']),
 dict(f='2kr4/pp1n1ppp/2p5/8/5B2/5Q2/PPP1BPPP/6K1 w - - 0 1',q='Der Bauer b7 schützt noch. Reiß die Stellung mit einem Opfer auf.',m=['f3c6'],ok='Der b-Bauer muss schlagen und gibt die Diagonale frei.',nx='Die Dame opfert sich auf c6 mit Schach.'),
 dict(f='2kr4/pp1n1ppp/2Q5/8/5B2/8/PPP1BPPP/6K1 b - - 0 1',v='b7c6',q='Schalte den zweiten Scheinwerfer an.',m=['matt'],ok='Ein Läufer gibt Schach, der andere bewacht b8 und c7.',nx='Der Läufer e2 hat jetzt freie Sicht nach a6.'),
 dict(z=1,u='opfer',t='Merke: Gegen den lang rochierten König sind zwei Läufer besonders gefährlich. Achte auf Opfer auf c6.')]),
('anast','Anastasias Matt',[
 dict(f='5r2/4Nppk/8/7R/8/8/5PPP/6K1 b - - 0 1',o=1,t='Der Springer auf e7 nimmt die Felder g8 und g6, der Turm gibt am Rand Schach. Der eigene Bauer g7 versperrt den letzten Ausweg.',h=['g8','g6','g7']),
 dict(f='5r1k/4Nppp/8/7Q/8/4R3/5PPP/6K1 w - - 0 1',q='Der Bauer h7 hält die Linie noch zu. Öffne sie mit Gewalt.',m=['h5h7'],ok='Der König muss schlagen und steht auf der offenen Linie.',nx='Opfere die Dame auf h7.'),
 dict(f='5r1k/4NppQ/8/8/8/4R3/5PPP/6K1 b - - 0 1',v='h8h7',q='Bring den Turm.',m=['matt'],ok='Der Name stammt aus einem Roman von 1803, in dem die Stellung vorkommt.',nx='Der Turm e3 kann über die dritte Reihe auf die h-Linie.'),
 dict(z=1,u='matt2',t='Merke: Springer auf e7 und eine offene h-Linie, da liegt ein Matt in der Luft. Dafür darf auch die Dame gehen.')]),
('damen','Damenmatts',[
 dict(f='3rkr2/8/4Q3/8/8/8/5PPP/6K1 b - - 0 1',o=1,t='Das Epaulettenmatt: Links und rechts vom König stehen die eigenen Türme wie Schulterklappen einer Uniform. Die Dame nimmt ihm alles davor.',h=['d8','f8']),
 dict(f='3rkr2/8/8/8/8/1Q6/5PPP/6K1 w - - 0 1',q='Setze matt.',m=['matt'],ok='Die Dame steht zwei Felder entfernt und braucht nicht einmal Deckung.',nx='Die Dame gehört auf die e-Linie, mit genau einem Feld Abstand zum König.'),
 dict(f='6k1/5p1p/5PpQ/8/8/8/5PPP/6K1 w - - 0 1',q='Hier hilft ein vorgerückter Bauer. Setze matt.',m=['matt'],ok='Der Bauer auf f6 deckt die Dame. So ein Bauer vor dem König ist Gold wert.',nx='Welches Feld direkt neben dem König deckt dein Bauer f6?'),
 dict(z=1,u='matt1',t='Merke: Gedeckt setzt die Dame direkt neben dem König matt. Mit Abstand klappt es, wenn eigene Figuren ihn einsperren.')])]),
('Mehr Eröffnungen',[
('spanisch','Die Spanische Partie',[
 dict(f=N('e4 e5 Nf3 Nc6'),q='Die Spanische Partie beginnt wie die Italienische. Der Läufer geht aber weiter und greift den Verteidiger von e5 an.',m=['f1b5'],ok='Das kennst du aus Taktik II: Druck auf den Beschützer.',no=dict(f1c4='Das wäre Italienisch. Geh ein Feld weiter.'),nx='Der Läufer soll den Springer auf c6 angreifen.'),
 dict(f=N(SP),v='a7a6',q='Schwarz fragt den Läufer, was er will. Zieh dich zurück, aber behalte den Springer im Blick.',m=['b5a4'],ok='Der Druck bleibt bestehen.',no=dict(b5c6='Auch gut, das ist die Abtauschvariante. Hier behalten wir den Läufer.'),nx='Bleib auf der Diagonale nach c6.'),
 dict(f=N(SP+' a6 Ba4'),v='g8f6',q='Schwarz greift e4 an. Trotzdem hat jetzt etwas anderes Vorrang.',m=['e1g1'],ok='Nimmt Schwarz auf e4, holst du dir den Bauern über die e-Linie zurück.',nx='Denk an die dritte Regel für den Anfang.'),
 dict(f=N(SP+' a6 Ba4 Nf6 O-O'),v='f8e7',q='Nun decke e4 mit einem Turm.',m=['f1e1'],ok='Damit droht auch Lxc6 und dann Sxe5.',nx='Der Turm neben dem König gehört auf die e-Linie.'),
 dict(z=1,u='partie',t='Merke: e4, Sf3, Lb5, La4, Rochade, Te1. Danach folgen c3 und d4, um das Zentrum zu besetzen.')]),
('dgambit','Das Damengambit',[
 dict(f=N('d4 d5'),q='Greife das schwarze Zentrum mit einem Bauern an, auch wenn du ihn scheinbar verschenkst.',m=['c2c4'],ok='Das Damengambit. Es ist kein echtes Opfer, du bekommst den Bauern zurück.',nx='Der c-Bauer kann d5 angreifen.'),
 dict(f=N('d4 d5 c4'),v='d5c4',q='Schwarz nimmt an. Öffne deinem Läufer den Weg zu c4.',m=['e2e3','e2e4'],ok='Der Läufer holt sich den Bauern zurück. Festhalten kann Schwarz ihn kaum.',nx='Welcher Bauer steht dem Läufer f1 im Weg?'),
 dict(f=N('d4 d5 c4'),v='e7e6',q='Meist lehnt Schwarz ab. Entwickle einen Springer und erhöhe den Druck auf d5.',m=['b1c3'],ok='Bauer und Springer zielen jetzt auf d5.',no=dict(g1f3='Ein guter Zug, aber der andere Springer trifft d5 direkt.'),nx='Welcher Springer kann ein Feld mit Blick auf d5 erreichen?'),
 dict(f=N('d4 d5 c4 e6 Nc3'),v='g8f6',q='Der Springer deckt d5. Du weißt, was man mit Verteidigern macht: Fessle ihn.',m=['c1g5'],ok='Er kann sich nur bewegen, wenn die Dame es verkraftet.',nx='Der Läufer c1 kann den Springer an die Dame fesseln.'),
 dict(f=N('d4 d5 c4 e6 Nc3 Nf6 Bg5'),v='f8e7',q='Stütze das Zentrum und öffne den anderen Läufer.',m=['e2e3'],ok='Danach folgen Sf3, Ld3 und die Rochade.',nx='Ein kleiner Schritt mit dem e-Bauern.'),
 dict(z=1,u='partie',t='Merke: d4, c4, Sc3, Lg5, e3, Sf3. Der Druck auf d5 ist dein roter Faden.')]),
('sizil','Sizilianisch mit Schwarz',[
 dict(f=N('e4'),q='Die beliebteste kämpferische Antwort auf e4. Greife nach d4, aber mit dem c-Bauern.',m=['c7c5'],ok='Du spiegelst nicht, sondern schaffst ungleiche Stellungen. Beide Seiten können gewinnen.',nx='Der c-Bauer geht zwei Felder.'),
 dict(f=N('e4 c5'),v='g1f3',q='Bewache das Feld e5 mit einem Bauern.',m=['d7d6'],ok='So kann der weiße Bauer nicht einfach nach e5 vorrücken.',no=dict(b8c6='Auch sehr gut und oft gespielt. Hier nehmen wir den Bauernzug.',e7e6='Auch gut und oft gespielt. Hier soll der d-Bauer ziehen.'),nx='Der d-Bauer geht ein Feld.'),
 dict(f=N('e4 c5 Nf3 d6'),v='d2d4',q='Weiß öffnet die Stellung. Tausche den Flügelbauern gegen den Zentrumsbauern.',m=['c5d4'],ok='Ein guter Tausch: Du hast jetzt zwei Zentrumsbauern, Weiß nur einen.',nx='Schlage auf d4.'),
 dict(f=N('e4 c5 Nf3 d6 d4 cxd4'),v='f3d4',q='Entwickle einen Springer mit Angriff auf e4.',m=['g8f6'],ok='Weiß muss den Bauern decken, meist mit Sc3.',nx='Von f6 aus trifft der Springer e4.'),
 dict(f=N('e4 c5 Nf3 d6 d4 cxd4 Nxd4 Nf6'),v='b1c3',q='Jetzt wählst du dein System. Für den Anfang: Bereite mit dem g-Bauern den Läufer auf g7 vor.',m=['g7g6'],ok='Das ist der Drache. Der Läufer beherrscht bald die lange Diagonale.',no=dict(a7a6='Das ist die Najdorf-Variante, der Favorit vieler Weltmeister, aber mit viel Theorie.'),nx='Der g-Bauer geht ein Feld vor.'),
 dict(z=1,u='partie',t='Merke: c5, d6, cxd4, Sf6, g6, Lg7. Dein Spiel liegt am Damenflügel und auf der offenen c-Linie.')]),
('caro','Caro-Kann mit Schwarz',[
 dict(f=N('e4'),q='Solide und leicht zu lernen: Bereite d5 mit dem c-Bauern vor.',m=['c7c6'],ok='Schlägt Weiß später auf d5, nimmst du mit dem Bauern zurück.',nx='Der c-Bauer geht nur ein Feld.'),
 dict(f=N('e4 c6'),v='d2d4',q='Nun greif das Zentrum an.',m=['d7d5'],ok='Der Bauer e4 muss sich entscheiden: tauschen, decken oder vorrücken.',nx='Genau dafür war c6 gedacht.'),
 dict(f=N('e4 c6 d4 d5'),v='e4e5',q='Weiß rückt vor. Bring den Läufer heraus, bevor du ihn mit e6 einsperrst.',m=['c8f5'],ok='Das ist der große Vorteil gegenüber der Französischen Verteidigung: Der Läufer ist frei.',nx='Der Läufer auf c8 hat freie Bahn.'),
 dict(f=N('e4 c6 d4 d5 e5 Bf5'),v='g1f3',q='Jetzt darf der e-Bauer ziehen.',m=['e7e6'],ok='Deine Stellung ist fest wie eine Mauer. Später greifst du mit c5 das weiße Zentrum an.',nx='Stütze d5 und öffne den Läufer f8.'),
 dict(z=1,u='partie',t='Merke: c6, d5, Lf5, e6, dann Sd7 und Se7. Erst der Läufer, dann e6. Das ist wie beim Londoner System.')]),
('kid','Königsindisch mit Schwarz',[
 dict(f=N('d4'),q='Gegen d4 lässt du Weiß das Zentrum und greifst es später an. Beginne mit dem Königsspringer.',m=['g8f6'],ok='Er verhindert erst einmal e4.',nx='Der Springer neben dem Läufer f8 zieht zur Mitte.'),
 dict(f=N('d4 Nf6'),v='c2c4',q='Bereite dem Läufer einen Platz auf der langen Diagonale.',m=['g7g6'],ok='Das nennt man Fianchetto.',nx='Der g-Bauer macht Platz.'),
 dict(f=N('d4 Nf6 c4 g6'),v='b1c3',q='Stell ihn dorthin.',m=['f8g7'],ok='Von g7 aus zielt er quer über das ganze Brett.',nx='Der Läufer geht ein Feld schräg nach vorn.'),
 dict(f=N('d4 Nf6 c4 g6 Nc3 Bg7'),v='e2e4',q='Weiß hat ein riesiges Zentrum. Halte e5 im Auge.',m=['d7d6'],ok='So kann Weiß deinen Springer nicht sofort mit e5 verjagen.',no=dict(e8g8='Auch spielbar. Der Bauernzug ist genauer, weil er e5 gleich verhindert.'),nx='Der d-Bauer geht ein Feld.'),
 dict(f=N('d4 Nf6 c4 g6 Nc3 Bg7 e4 d6'),v='g1f3',q='Was fehlt noch?',m=['e8g8'],ok='Dein König steht sicher hinter dem Läufer.',nx='Die dritte Regel für den Anfang.'),
 dict(f=N('d4 Nf6 c4 g6 Nc3 Bg7 e4 d6 Nf3 O-O Be2'),q='Jetzt kommt der Plan: Greife das Zentrum mit dem e-Bauern an.',m=['e7e5'],ok='Schlägt Weiß zweimal, bekommst du den Bauern zurück. Schließt er die Stellung, stürmst du am Königsflügel.',nx='Der e-Bauer geht zwei Felder.'),
 dict(z=1,u='partie',t='Merke: Sf6, g6, Lg7, d6, Rochade, e5. Diese Züge passen gegen fast alles, was mit d4 beginnt.')])])]
OP='e4 e5 Nf3 d6 d4 Bg4 dxe5 Bxf3 Qxf3 dxe5 Bc4 Nf6 Qb3 Qe7 Nc3 c6 Bg5 b5'
LE='e4 e5 Nf3 d6 Bc4 Bg4 Nc3 g6'
RT='e4 c6 d4 d5 Nc3 dxe4 Nxe4 Nf6 Qd3 e5 dxe5 Qa5+ Bd2 Qxe5 O-O-O Nxe4'
UN='e4 e5 f4 exf4 Bc4 Qh4+ Kf1 b5 Bxb5 Nf6 Nf3 Qh6 d3 Nh5 Nh4 Qg5 Nf5 c6 g4 Nf6 Rg1 cxb5 h4 Qg6 h5 Qg5 Qf3 Ng8 Bxf4 Qf6 Nc3 Bc5 Nd5 Qxb2 Bd6 Bxg1 e5 Qxa1+ Ke2 Na6'
IM='e4 e5 Nf3 Nc6 Bc4 Bc5 b4 Bxb4 c3 Ba5 d4 exd4 O-O d3 Qb3 Qf6 e5 Qg6 Re1 Nge7 Ba3 b5 Qxb5 Rb8 Qa4 Bb6 Nbd2 Bb7 Ne4 Qf5 Bxd3 Qh5 Nf6+ gxf6 exf6 Rg8 Rad1 Qxf3'
K+=[('Verteidigen',[
('abwehr','Mattdrohungen abwehren',[
 dict(f='r4rk1/pp3ppp/3b4/8/7q/2N5/PPP1QPPP/R4RK1 w - - 0 1',t='Jetzt bist du in der Verteidigung. Keine Panik: Suche zuerst genau das Feld, auf dem es gefährlich wird. Erst dann überlegst du dir einen Zug.'),
 dict(q='Schwarz droht matt. Auf welchem Feld? Tippe darauf.',s=['h2'],ok='Die Dame würde schlagen, der Läufer deckt sie. Zwei Angreifer, und nur dein König verteidigt.',nx='Dame und Läufer zielen auf denselben Bauern.'),
 dict(q='Wehre die Drohung ab und greife dabei die Dame an.',m=['g2g3'],ok='Der Bauer versperrt dem Läufer den Weg, und die Dame muss weichen. Abwehr mit Gegenangriff ist die beste Abwehr.',no=dict(h2h3='Das hilft auch. Es gibt aber einen Bauernzug, der zugleich die Dame angreift.',f2f4='Das versperrt den Läufer. Ein anderer Bauernzug greift zusätzlich die Dame an.'),nx='Ein kleiner Bauernzug direkt vor deinem König genügt.'),
 dict(q='Was solltest du bei einer Mattdrohung zuerst tun?',c=['Schnell ziehen','Mattfeld finden'],i=1,ok='Wenn du das Feld kennst, siehst du auch alle Wege: decken, sperren, schlagen oder dem König Luft machen.',nx='Ein schneller Zug hilft nur, wenn du weißt, wogegen.'),
 dict(z=1,t='Merke: Mattfeld finden, dann decken, sperren, schlagen oder fliehen. Nimm den Zug, der nebenbei selbst etwas droht.')]),
('gegen','Der Gegenangriff',[
 dict(f='r2r2k1/5ppp/8/8/8/5p1q/3Q1P1P/3RR1K1 w - - 0 1',t='Schwarz droht Dg2 matt, und decken ist schwierig. Aber du bist am Zug. Wer Schach gibt, bestimmt das Tempo. Vielleicht bist du schneller.',a=['h3g2']),
 dict(q='Prüfe alle Schachs. Eines gewinnt sofort.',m=['d2d8'],ok='Ein Damenopfer. Schwarz muss zurückschlagen und kommt nicht mehr zum Matt.',nx='Die Grundreihe von Schwarz ist nur durch die Türme geschützt.'),
 dict(f='r2Q2k1/5ppp/8/8/8/5p1q/5P1P/3RR1K1 b - - 0 1',v='a8d8',q='Beende es.',m=['matt'],ok='Einen Zug bevor du selbst matt gewesen wärst.',nx='Schlage mit dem Turm auf d8.'),
 dict(z=1,u='matt2',t='Merke: Vor jeder Verteidigung kurz alle eigenen Schachs prüfen. Manchmal ist Angriff schneller als Abwehr.')]),
('dauer','Dauerschach',[
 dict(f='6k1/6p1/5p2/7Q/8/1q6/r5PP/7K w - - 0 1',t='Du liegst einen Turm zurück, und die schwarzen Figuren stehen nah an deinem König. Gewinnen kannst du kaum noch, ein Remis aber retten.'),
 dict(q='Gib Schach.',m=['h5e8'],ok='Der König kann nur nach h7.',nx='Die Dame erreicht die Grundreihe von Schwarz auf e8.'),
 dict(f='4Q1k1/6p1/5p2/8/8/1q6/r5PP/7K b - - 0 1',v='g8h7',q='Und wieder Schach. Achte darauf, dass du es danach wiederholen kannst.',m=['e8h5'],ok='Jetzt muss er zurück nach g8, und alles beginnt von vorn.',nx='Geh dorthin zurück, wo die Dame hergekommen ist.'),
 dict(f='8/6pk/5p2/7Q/8/1q6/r5PP/7K b - - 0 1',v='h7g8',q='Kommt dreimal dieselbe Stellung aufs Brett, wie endet die Partie?',c=['Remis','Du verlierst'],i=0,ok='Ein halber Punkt aus einer verlorenen Stellung. Das nennt man Dauerschach.',nx='Dreimal dieselbe Stellung kennst du aus dem Endspielbereich.'),
 dict(z=1,t='Merke: Stehst du auf Verlust, suche ein Dauerschach. Führst du, dann lass dem Gegner keines.')]),
('pattret','Rettung durch Patt',[
 dict(f='4Q3/6pk/7p/8/8/6q1/1r6/7K w - - 0 1',t='Eine hoffnungslose Stellung. Sieh dir aber deinen König an: Er hat kein einziges freies Feld. Wäre die Dame nicht da, wäre das Patt.',h=['g1','g2','h2']),
 dict(q='Werde deine Dame mit Schach los.',m=['e8g8'],ok='Schlägt der König, hast du keinen Zug mehr. Eine solche Figur heißt Desperado.',no=dict(e8g6='Auch das führt zum Patt. Zeig es mir mit Schach auf g8.',e8h8='Auch das führt zum Patt. Zeig es mir mit Schach auf g8.'),nx='Opfere die Dame direkt neben dem König.'),
 dict(f='6Q1/6pk/7p/8/8/6q1/1r6/7K b - - 0 1',v='h7g8',q='Du bist am Zug. Was ist das?',c=['Matt','Patt'],i=1,ok='Kein Schach, kein Zug: unentschieden, trotz Turm und Dame weniger.',nx='Gibt gerade jemand deinem König Schach?'),
 dict(z=1,t='Merke: Hat dein König kein Feld mehr, opfere deine letzten Figuren. Führst du, lass dem Gegner immer einen Zug.')])]),
('Endspiel II',[
('zugzwang','Zugzwang',[
 dict(f='4k3/8/4K3/4P3/8/8/8/8 w - - 0 1',t='Im Schach muss man ziehen, auch wenn jeder Zug schadet. Das heißt Zugzwang. In Bauernendspielen entscheidet er fast alles.'),
 dict(q='Dein König steht vor dem Bauern. Mach ihm Platz, bleib aber vorn.',m=['e6d6','e6f6'],ok='Der Bauer darf nun laufen, und dein König begleitet ihn.',nx='Geh einen Schritt zur Seite, nicht zurück.'),
 dict(f='4k3/8/3K4/4P3/8/8/8/8 b - - 0 1',v='e8d8',q='Jetzt der Bauer.',m=['e5e6'],ok='Schritt für Schritt wird es eng.',nx='Der König steht gut, also zieht der Bauer.'),
 dict(f='3k4/8/3KP3/8/8/8/8/8 b - - 0 1',v='d8e8',q='Und weiter.',m=['e6e7'],ok='Schwarz hat nur noch einen einzigen Zug, und der verliert.',nx='Schieb den Bauern noch ein Feld vor.'),
 dict(f='4k3/4P3/3K4/8/8/8/8/8 b - - 0 1',v='e8f7',q='Er musste weg. Sichere das Umwandlungsfeld.',m=['d6d7'],ok='Der Bauer wird zur Dame. Dürfte Schwarz aussetzen, wäre es remis.',nx='Dein König muss e8 bewachen.'),
 dict(z=1,u='e:o',t='Merke: Bring den Gegner in eine Lage, in der jeder Zug schadet. Im Bauernendspiel ist Ziehen oft ein Nachteil.')]),
('rand','Randbauer und falscher Läufer',[
 dict(f='k7/8/1K6/P7/8/8/8/8 w - - 0 1',t='Ein Mehrbauer gewinnt nicht immer. Am Rand fehlt dem Angreifer eine Seite, um den König aus der Ecke zu treiben.',h=['a8']),
 dict(q='Kann Weiß hier gewinnen?',c=['Ja','Nein'],i=1,ok='Der König pendelt in der Ecke, oder er steht patt. Mit fast jedem anderen Bauern wäre das gewonnen.',nx='Stell dir den Bauern auf a7 vor. Welche Felder hat der König dann noch?'),
 dict(f='7k/8/5K2/7P/8/3B4/8/8 w - - 0 1',q='Sogar mit einem Läufer mehr? Der Bauer will nach h8, der Läufer zieht auf weißen Feldern.',c=['Gewonnen','Remis'],i=1,ok='h8 ist ein schwarzes Feld. Der Läufer kann den König dort nie vertreiben.',nx='Welche Farbe hat das Feld h8?'),
 dict(f='7k/8/5K2/7P/8/4B3/8/8 w - - 0 1',q='Und wenn der Läufer auf schwarzen Feldern zieht?',c=['Gewonnen','Remis'],i=0,ok='Jetzt kontrolliert er die Ecke. Das ist der richtige Läufer.',nx='Kann der Läufer jetzt das Feld h8 angreifen?'),
 dict(z=1,t='Merke: Randbauer allein ist meist remis, auch mit dem falschen Läufer. Der Läufer muss das Umwandlungsfeld beherrschen.')]),
('entfernt','Der entfernte Freibauer',[
 dict(f='8/5pp1/4k2p/8/P3K3/7P/5PP1/8 w - - 0 1',t='Am Königsflügel steht es drei gegen drei. Dein a-Bauer ist weit weg vom Geschehen. Genau das macht ihn so wertvoll: Er ist ein Köder.',h=['a4']),
 dict(q='Schick den Köder los.',m=['a4a5'],ok='Der schwarze König muss hinterher, sonst bekommst du eine Dame.',nx='Zieh den Freibauern vor.'),
 dict(f='8/5pp1/4k2p/P7/4K3/7P/5PP1/8 b - - 0 1',v='e6d6',q='Er läuft zum a-Bauern. Wohin läuft dein König?',m=['e4f5'],ok='Während er deinen Köder fängt, frisst dein König die anderen Bauern.',nx='Auf der anderen Seite stehen drei schutzlose Bauern.'),
 dict(z=1,t='Merke: Ein Freibauer weit weg vom Rest lockt den König fort. Du gibst ihn her und gewinnst dafür auf der anderen Seite.')]),
('laeuferb','Dame gegen Bauer',[
 dict(f='8/8/8/4K3/8/1Q6/2p5/1k6 b - - 0 1',t='Du hast Schwarz und nur noch einen Bauern gegen eine Dame. Er steht kurz vor der Umwandlung, aber du stehst im Schach. Normalerweise wäre das verloren.'),
 dict(q='Auf der c-Linie gibt es einen Trick. Wohin mit dem König?',m=['b1a1'],ok='Du lässt den Bauern scheinbar im Stich.',no=dict(b1c1='Das ist der übliche Fehler. Der weiße König kommt heran, und du verlierst.'),nx='Geh in die Ecke, auch wenn das falsch aussieht.'),
 dict(f='8/8/8/4K3/8/1Q6/2p5/k7 w - - 0 1',v='b3c2',q='Weiß hat den Bauern geschlagen. Und nun?',c=['Verloren','Patt'],i=1,ok='Die Falle ist zugeschnappt: remis. Dasselbe klappt mit Bauern auf der f-Linie und ähnlich auf a und h.',nx='Hat dein König noch ein Feld? Steht er im Schach?'),
 dict(z=1,u='e:dp',t='Merke: Gegen einen Bauern auf der vorletzten Reihe gewinnt die Dame meist. Bei Rand- und Läuferbauern rettet oft das Patt.')]),
('unterv','Die Unterverwandlung',[
 dict(f='8/k1P5/3q4/8/8/8/5PPP/6K1 w - - 0 1',t='Fast immer wird der Bauer zur Dame. Hier wäre das ein Fehler: Schwarz antwortet Dd1 und setzt matt. Du brauchst einen Zug mit Schach.',a=['d6d1']),
 dict(q='Wandle den Bauern in die richtige Figur um.',m=['c7c8n'],ok='Ein Springer! Schach und Gabel zugleich.',no=dict(c7c8q='Dann kommt Dd1 matt. Welche Figur gibt von c8 aus Schach auf a7?',c7c8r='Auch der Turm gibt kein Schach, und Schwarz setzt auf d1 matt.',c7c8b='Der Läufer gibt kein Schach, und Schwarz setzt auf d1 matt.'),nx='Der Bauer soll nach c8. Welche Figur gibt dort Schach?'),
 dict(f='2N5/k7/3q4/8/8/8/5PPP/6K1 b - - 0 1',v='a7b7',q='Ernte.',m=['c8d6'],ok='Die Dame ist weg, und du hast einen Springer und drei Bauern mehr.',nx='Der Springer kann schlagen.'),
 dict(z=1,u='umwandlung',t='Merke: Vor jeder Umwandlung kurz prüfen: Droht mir etwas, oder setze ich patt? Dann ist eine kleinere Figur oft besser.')])]),
('Berühmte Partien',[
('legal','Das Matt von Légal',[
 dict(f=N(LE),t='Diese Falle spielte Kermur de Légal um 1750 in Paris. Der Läufer auf g4 fesselt deinen Springer an die Dame. Scheinbar darf er nicht ziehen.',a=['g4d1']),
 dict(q='Zieh ihn trotzdem und nimm den Bauern.',m=['f3e5'],ok='Schwarz kann die Dame schlagen. Genau darauf wartest du.',nx='Der Springer schlägt auf e5.'),
 dict(f=N(LE+' Nxe5'),v='g4d1',q='Die Dame ist weg. Gib Schach.',m=['c4f7'],ok='Der König hat nur ein einziges Feld.',nx='Der Läufer schlägt den wunden Punkt f7.'),
 dict(f=N(LE+' Nxe5 Bxd1 Bxf7+'),v='e8e7',q='Drei kleine Figuren gegen den ganzen Hofstaat.',m=['matt'],ok='Springer, Springer, Läufer. Die schwarze Dame sieht nur zu.',nx='Dein zweiter Springer springt in die Mitte.'),
 dict(z=1,u='matt2',t='Merke: Eine Fesselung an die Dame ist kein Verbot. Kannst du danach matt setzen, darf die Dame ruhig verloren gehen.')]),
('oper2','Morphys Opernpartie',[
 dict(f=N(OP),t='Paris 1858: Paul Morphy spielt in der Oper gegen den Herzog von Braunschweig und Graf Isouard. Seine Figuren sind entwickelt, die schwarzen schlafen noch.'),
 dict(q='Der Bauer b5 greift den Läufer an. Statt auszuweichen, opfert Morphy den Springer.',m=['c3b5'],ok='Er gibt eine Figur, um den König in der Mitte festzuhalten.',nx='Der Springer schlägt den frechen Bauern.'),
 dict(f=N(OP+' Nxb5'),v='c6b5',q='Hol dir den zweiten Bauern mit Schach.',m=['c4b5'],ok='Die Diagonale zum König ist offen.',nx='Der Läufer schlägt auf b5.'),
 dict(f=N(OP+' Nxb5 cxb5 Bxb5+'),v='b8d7',q='Der Springer ist gefesselt. Bring mit einem Zug einen Turm ins Spiel.',m=['e1c1'],ok='Die lange Rochade: König sicher, Turm auf der d-Linie.',nx='Denk an den Zug, der zwei Figuren bewegt.'),
 dict(f=N(OP+' Nxb5 cxb5 Bxb5+ Nbd7 O-O-O'),v='a8d8',q='Schlage den Verteidiger, auch wenn es einen Turm kostet.',m=['d1d7'],ok='Schwarz muss zurückschlagen und ist wieder gefesselt.',nx='Der Turm schlägt auf d7.'),
 dict(f=N(OP+' Nxb5 cxb5 Bxb5+ Nbd7 O-O-O Rd8 Rxd7'),v='d8d7',q='Der andere Turm steht noch untätig. Hol ihn.',m=['h1d1'],ok='Jede weiße Figur spielt mit. Bei Schwarz stehen Läufer und Turm noch am Anfang.',nx='Der Turm h1 gehört auf die d-Linie.'),
 dict(f=N(OP+' Nxb5 cxb5 Bxb5+ Nbd7 O-O-O Rd8 Rxd7 Rxd7 Rd1'),v='e7e6',q='Noch ein Schlag auf d7.',m=['b5d7'],ok='Den Rest kennst du aus dem Kapitel über die Mattbilder.',nx='Der Läufer schlägt mit Schach.'),
 dict(f=N(OP+' Nxb5 cxb5 Bxb5+ Nbd7 O-O-O Rd8 Rxd7 Rxd7 Rd1 Qe6 Bxd7+'),v='f6d7',q='Das berühmte Opfer.',m=['b3b8'],ok='Der Springer wird weggelenkt.',nx='Die Dame opfert sich auf der achten Reihe.'),
 dict(f=N(OP+' Nxb5 cxb5 Bxb5+ Nbd7 O-O-O Rd8 Rxd7 Rxd7 Rd1 Qe6 Bxd7+ Nxd7 Qb8+'),v='d7b8',q='Und Schluss.',m=['matt'],ok='Vorhang! Nur ein Turm und ein Läufer sind Weiß geblieben, und sie genügen.',nx='Der Turm auf der d-Linie vollendet es.'),
 dict(z=1,u='partie',t='Merke: Entwickle schneller als der Gegner, halte seinen König in der Mitte fest und öffne Linien. Morphy zeigt alles in 17 Zügen.')]),
('reti10','Réti gegen Tartakower',[
 dict(f=N(RT),t='Wien 1910, eine schnelle Partie zwischen zwei Meistern. Schwarz hat gerade einen Springer geschlagen und steht scheinbar gut. Sein König aber ist noch in der Mitte.'),
 dict(q='Opfere die Dame, um den König auf die d-Linie zu ziehen.',m=['d3d8'],ok='Eine Hinlenkung, wie du sie aus Taktik II kennst.',nx='Die Dame gibt auf d8 Schach.'),
 dict(f=N(RT+' Qd8+'),v='e8d8',q='Jetzt ein Abzug mit Doppelschach.',m=['d2g5'],ok='Turm und Läufer geben zugleich Schach. Der König muss laufen.',nx='Zieh den Läufer so, dass auch er Schach gibt.'),
 dict(f=N(RT+' Qd8+ Kxd8 Bg5+'),v='d8c7',q='Vollende die Kurzpartie.',m=['matt'],ok='Matt im elften Zug, gegen einen der besten Spieler seiner Zeit.',nx='Der Läufer geht nach d8, der Turm deckt ihn.'),
 dict(z=1,u='abzug',t='Merke: Doppelschach ist die stärkste Form des Abzugs. Der König muss ziehen, und oft hat er kein gutes Feld.')]),
('unsterb','Die Unsterbliche Partie',[
 dict(f=N(UN),t='London 1851, Anderssen gegen Kieseritzky. Weiß hat schon beide Türme und einen Läufer geopfert. Zähle die Figuren, die wirklich am Angriff teilnehmen.'),
 dict(q='Beginne mit dem Springer und nimm einen Bauern mit Schach.',m=['f5g7'],ok='Der König hat nur d8.',nx='Der Springer auf f5 kann mit Schach schlagen.'),
 dict(f=N(UN+' Nxg7+'),v='e8d8',q='Jetzt opfert Anderssen auch noch die Dame.',m=['f3f6'],ok='Der Springer g8 muss schlagen und gibt das Feld e7 frei.',nx='Welches Feld bewacht der Springer g8? Lenke ihn weg.'),
 dict(f=N(UN+' Nxg7+ Kd8 Qf6+'),v='g8f6',q='Der letzte Zug der berühmtesten Partie der Welt.',m=['matt'],ok='Drei Leichtfiguren besiegen eine fast vollständige Armee.',nx='Der Läufer geht nach e7.'),
 dict(z=1,u='matt3',t='Merke: Es zählt nicht, wie viele Figuren du hast, sondern wie viele beim König ankommen. Die schwarzen standen alle weit weg.')]),
('immer','Die Immergrüne Partie',[
 dict(f=N(IM),t='Berlin 1852, Anderssen gegen Dufresne. Schwarz droht auf g2 matt zu setzen. Weiß ist am Zug und rechnet eine lange Variante, in der jeder Zug Schach gibt.',a=['f3g2']),
 dict(q='Öffne die Stellung um den König mit einem Turmopfer.',m=['e1e7'],ok='Schach! In der Partie schlug Schwarz mit dem Springer zurück.',nx='Der Turm auf der e-Linie schlägt mit Schach.'),
 dict(f=N(IM+' Rxe7+'),v='c6e7',q='Und nun die Dame.',m=['a4d7'],ok='Der König wird nach d7 gezogen, mitten ins Feuer.',nx='Die Dame schlägt auf d7.'),
 dict(f=N(IM+' Rxe7+ Nxe7 Qxd7+'),v='e8d7',q='Doppelschach!',m=['d3f5'],ok='Turm und Läufer greifen gleichzeitig an.',nx='Zieh den Läufer von der d-Linie weg, und zwar mit Schach.'),
 dict(f=N(IM+' Rxe7+ Nxe7 Qxd7+ Kxd7 Bf5+'),v='d7e8',q='Treib ihn weiter.',m=['f5d7'],ok='Er kann nur noch zur Seite.',nx='Der Läufer stellt sich direkt vor den König.'),
 dict(f=N(IM+' Rxe7+ Nxe7 Qxd7+ Kxd7 Bf5+ Ke8 Bd7+'),v='e8f8',q='Der Schlusspunkt.',m=['matt'],ok='Der Bauer f6 deckt den Läufer. Ein kleiner Bauer, eine große Rolle.',nx='Dein anderer Läufer schlägt auf e7.'),
 dict(z=1,u='opfer',t='Merke: Droht der Gegner matt, darfst du ihm keine Pause lassen. Hier war jeder Zug ein Schach.')]),
('retist','Das Wunder von Réti',[
 dict(f='7K/8/k1P5/7p/8/8/8/8 w - - 0 1',t='Eine Studie von Richard Réti, 1921. Dein König ist zwei Schritte zu langsam für den h-Bauern, und dein eigener Bauer ist verloren. Trotzdem ist es remis.'),
 dict(q='Lauf diagonal, dann näherst du dich beiden Bauern zugleich.',m=['h8g7'],ok='Auf dem Schachbrett ist der schräge Weg nicht länger als der gerade.',nx='Zieh schräg nach links unten.'),
 dict(f='8/6K1/k1P5/7p/8/8/8/8 b - - 0 1',v='h5h4',q='Weiter auf der Diagonale.',m=['g7f6'],ok='Jetzt drohst du zweierlei: den h-Bauern einzuholen oder deinem c-Bauern zu helfen.',nx='Bleib auf der Diagonale.'),
 dict(f='8/8/k1P2K2/8/7p/8/8/8 b - - 0 1',v='h4h3',q='Er läuft davon. Dann hilf deinem Bauern.',m=['f6e7','f6e6'],ok='Beide Bauern werden zur Dame, und das ist remis.',nx='Dein König muss näher an den c-Bauern heran.'),
 dict(z=1,t='Merke: Ein König kann zwei Ziele auf einmal verfolgen. Suche im Endspiel immer den Weg, der beide Möglichkeiten offen lässt.')])])]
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
for kap,L in K[8:9]:
    for id,ti,ss in L: assert chess.Board(ss[0]['f']).is_checkmate(),id
for x in('6k1/6p1/7p/8/8/6q1/1r6/7K w - - 0 1','8/8/8/4K3/8/8/2Q5/k7 b - - 0 1'):
    b=chess.Board(x); assert b.is_stalemate(),x
b=chess.Board('8/k1P5/3q4/8/8/8/5PPP/6K1 w - - 0 1'); b.push_uci('c7c8q'); b.push_uci('d6d1'); assert b.is_checkmate()
b=chess.Board('k7/2Q5/8/8/8/8/8/2K5 b - - 0 1'); assert b.is_stalemate(); assert chess.Board('7k/5Q2/6K1/8/8/8/8/8 b - - 0 1').is_stalemate(); assert chess.Board('k7/1Q6/1K6/8/8/8/8/8 b - - 0 1').is_checkmate(); assert chess.Board('R5k1/5ppp/8/8/8/8/5PPP/6K1 b - - 0 1').is_checkmate()
b=chess.Board('7k/8/5K2/8/8/8/8/6Q1 w - - 0 1'); b.push_uci('g1g6'); assert b.is_stalemate()
b=chess.Board(SM); b.push_uci('g8f6'); b.push_uci('h5f7'); assert b.is_checkmate()
b=chess.Board('3r2k1/p4ppp/8/8/8/8/5PPP/R5K1 w - - 0 1'); b.push_uci('a1a7'); b.push_uci('d8d1'); assert b.is_checkmate()
b=chess.Board('6k1/5ppp/8/8/8/2N5/5PPP/3r2K1 w - - 0 1'); print('Auswege',[b.san(m) for m in b.legal_moves])
b=chess.Board('3r2k1/p4pp1/1pn4p/3b3n/8/8/5PPP/3QR1K1 w - - 0 1'); print('ungedeckt',[chess.square_name(q) for q,p in b.piece_map().items() if not p.color and p.piece_type!=6 and not b.attackers(False,q)])
json.dump([dict(k=k,l=[dict(id=i,n=t,s=s) for i,t,s in L]) for k,L in K],open('kurs.json','w'),ensure_ascii=False,indent=0)
print(sum(len(s) for k,L in K for *_,s in L),'Schritte')
