# V64 – Diamanten an tiefen Unterwasserwänden

V64 ergänzt V63 um zwei zusätzliche Versuche pro Ozean-Chunk auf Y=−52 bis +16. Die Regel sucht bis zu vier Blöcke seitlich von einem Startpunkt im Wasser nach Stein oder Tiefenschiefer. Jeder erfolgreiche Versuch setzt einen Erzblock in die Wand. Eine senkrechte Felsfläche mit direktem Wasserkontakt dient als Näherung für eine Unterwasserspalte. Die Regel prüft die Durchgängigkeit eines Tauchwegs nicht.

Die bisherige Ozeanregel bis Y=+35, die trockenen Höhlenregeln und der Filter für vollständige eingeschlossene Adern werden unverändert aus V63 gebaut. Das neue Merkmal wirkt beim Generieren von Chunks.

Die ersten Versuche wurden im Ozean-Ausschnitt von Seed 919033 und im gemischten Ausschnitt 920027 mit den gespeicherten V63-Scans verglichen. Ein Versuch im kleineren Höhenband Y=−52 bis +8 lieferte keine zusätzlichen Erzpositionen. Sechs Versuche im erweiterten Höhenband erhöhten im Ozean-Ausschnitt die Zahl der Gruppen mit Wasserkontakt von 3 auf 13. Für V64 wurden daher zwei Versuche gewählt. Ein weiterer Ozean-Ausschnitt auf Seed 940041 wurde vor dem abschließenden Lauf als Gegenprobe festgelegt.

## Vergleich in Bedrock

Bedrock Dedicated Server 1.26.61.1, drei Ausschnitte mit je 8×8 Chunks. Verglichen wurden dieselben Seeds und Koordinaten vor der Ausdünnung. Als Fundstelle zählt eine über Blockflächen verbundene Erzgruppe mit mindestens einem direkten Wasserkontakt.

| Gebiet | Wasserkontaktgruppen in v0.1.16 | Wasserkontaktgruppen in v0.1.17 | Y der neuen Erzpositionen |
| --- | ---: | ---: | --- |
| Ozean, 919033 | 3 | 7 | 0, +8, +11, +15 |
| Küstengebiet mit üppigen Höhlen, 920027 | 15 | 17 | −45 |
| Ozean, 940041 | 3 | 5 | −2, +2 |
| Gesamt | 21 | 29 | 7 neue Erzpositionen |

Alle sieben neuen Erzblöcke grenzen seitlich direkt an Wasser. Alle ursprünglichen Erzpositionen blieben in den Vergleichsausschnitten erhalten. Die Zahl der luftberührten Fundstellen blieb in jedem Gebiet gleich. Die Gruppe mit Wasserkontakt ist eine technische Näherung. Der Scan misst weder die Erreichbarkeit vom Meer aus noch die Ausbeute pro Tauchgang. Die Stichprobe erlaubt keine allgemeine Prozentprognose. Die Rohdaten und Koordinaten liegen unter `data/research/v64-ocean-final-2026-12-13/`. Die Bedrock-Funktion ist in der [Dokumentation zur Oberflächensuche](https://learn.microsoft.com/en-us/minecraft/creator/reference/content/featuresreference/examples/features/minecraft_snap_to_surface_feature?view=minecraft-bedrock-stable) beschrieben.

Das historische [Cave Diamonds v0.1.17](https://github.com/sl4ng3r/diamonds-for-adventure/blob/a26b85b/dist/cave-diamonds-v0.1.17.mcpack) wird mit `python3 -m tools.build_v64 --package` ins lokale Archiv gebaut. Beim Vergleich der Paketdateien unterscheiden sich v0.1.16 und v0.1.17 nur durch die zusätzliche Regel und das Manifest.
