Hier kommt die Theorie hinein:
1. Verlustfreie Dekomprimierung:
     Es wird die Größe der Daten verringert und es gehen keine Daten verloren (kein einzelner Bit)
2. Präfixcode:
     Bei einem Präfixcode ist jeder Code eindeutig und der Anfang des einen Codes kann nicht als anderer betrachtet werden.
     So brauch man keinen wertvollen Platz an Leerzeichen verschwenden
3./4. Codierung:
     Anhand der Häufigkeit von Zeichen wird eine Text spezifische Codierung erstellt, dabei ist diese Codierung Präfixfrei
     Häufige Zeichen haben weniger Code und seltenere haben längeren Code (so ist der Gesamt Code möglichst kurz)
5. Baum bauen:
     Der Baum mit der Kleinsten Häufigkeit in der Wurzel wird mit dem mit der zweit kleinsten zusammengefügt
     Die Liste in welcher die Bäume stehen sind die Bäume von klein nach groß geordnet
6. Warum Präfixfrei:
     Zeichen müssen in Blättern stehen und so ist es Präfixfrei
     Dadurch, dass die Codierung Text spezifisch erstellt wird, ist die mittlere Codewortlänge ziemlich gering (man braucht keine Leerzeichen durch Präfixfrei)
