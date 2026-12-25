# BEAST LEARN

Unter Linux im Checkout mit den Build-Abhängigkeiten aus README.md, Python 3.10+, Pillow und DejaVu Sans Bold den Befehl `python3 learn.py` ausführen. Für die reine Vorbereitung `python3 learn.py --prepare`. Das normale build.sh im Stammverzeichnis baut weiterhin ANALOGBEAST. Das Lerninstrument hat die eigene UID AbL1. Build-Ausgabe unter build/learn/dist/. Noch kein bestätigter ARM-Build oder Hardwaretest.

Lektion wählt einen von 63 aufeinander aufbauenden Klängen. Bei Anteil 100 hört man die aktuelle Stufe, bei 0 die vorherige. Auswahlparameter wechseln ab 50. Bei Stufe 1 ist Anteil ohne Wirkung. Volume langsam aufdrehen. Noten neu anschlagen, besonders bei Hüllkurven und Glide.

Die Werte sind feste Beispiele. Änderungen an Anteil werden beim Wechsel der Lektion auf der MPC beibehalten. Zum Weitergehen Anteil auf 100 stellen. Freies Editieren aller Klangparameter ist in der WEB-Ausgabe möglich.

Die Kursquelle liegt in learn.py. Nach Änderungen build/learn/course.js nach analogBEAST-WEB/public/course.js übernehmen und dort den Audiotest wiederholen. Die beiden Engines haben unterschiedliche FIELD-Versionsstände.
