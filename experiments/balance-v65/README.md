# V65 – Ganze Diamantadern an Unterwasserflächen

V65 setzt sowohl bei der normalen Ozeanregel als auch beim Bonus in tiefen Meeresspalten auf Adern mit drei oder vier Blöcken. Beide Größen haben dasselbe Gewicht. Das Paket setzt zuerst den Block am Wasser und erweitert die Ader Block für Block in angrenzendes Gestein. Die Zusatzblöcke dürfen weder an Luft noch an Wasser oder Lava grenzen. Wenn passendes Gestein fehlt oder die Höhenobergrenze Y=+35 eine Erweiterung verhindert, kann die Ader kürzer ausfallen.

Die Ozeanregeln wählen weiterhin dieselben Höhenbänder und verwenden dieselbe Zahl von Platzierungsversuchen wie V64. Die trockenen Höhlenregeln und die Ausdünnung entsprechen V64. Die Reihenfolge für die Erweiterung verwendet Bedrocks [Sequenzfunktion](https://learn.microsoft.com/en-us/minecraft/creator/reference/content/featuresreference/examples/features/minecraft_sequence_feature?view=minecraft-bedrock-stable).

## Kontrollierte Bedrock-Prüfung

Bedrock Dedicated Server 1.26.61.1. In acht direkten Versuchen an einer schmalen Spalte, breiten Wand, einem Boden und einer Decke entstanden jeweils zusammenhängende Adern mit insgesamt drei oder vier Erzblöcken. In jedem Fall berührte nur der erste Block direkt Wasser. Die beiden Kontrollversuche mit Luft oder Lava platzierten kein Erz. Auf Y=+35 blieb in zwei Tests an einer flachen Decke ein einzelner Block übrig. Oberhalb dieser Grenze wurde kein Erz platziert.

In einem weiteren Test blieb je eine Dreier- und Viererader beim Aufruf der Ausdünnung vollständig an ihren ursprünglichen Positionen erhalten.

## Natürliche Generierung

Drei Ausschnitte mit je 8×8 Chunks, verglichen mit v0.1.17 an denselben Seeds und Koordinaten vor der Ausdünnung. Als Ader zählt für diesen Vergleich die Verbindung über Blockflächen.

| Gebiet | Wasserkontaktgruppen in v0.1.17 | Wasserkontaktgruppen in v0.1.18 | Größe an den bekannten Bonuspositionen |
| --- | ---: | ---: | --- |
| Ozean, 919033 | 7 | 7 | 4, 4, 4, 4 |
| Küstengebiet mit üppigen Höhlen, 920027 | 17 | 15 | 1 |
| Ozean, 940041 | 5 | 5 | 4, 4 |

Sechs der sieben Bonuspositionen, die in v0.1.17 Einzelfunde waren, lagen in v0.1.18 in Viereradern. Pro gemessener Bonusader berührte genau ein Block direkt Wasser. Der Einzelfund lag auf Y=−45. Im gemischten Küstengebiet blieb die Zahl der einzelnen Erzblöcke mit Wasserkontakt bei 21. Die Zahl der luftberührten Fundstellen blieb in allen drei Gebieten gleich.

Die Rohdaten, der Vorher-Nachher-Vergleich und die kontrollierten Versuche stehen unter `data/research/v65-ocean-2026-12-13/`. Die Stichprobe erlaubt keine allgemeine Aussage über die Häufigkeit kleiner Adern in anderen Welten. Die Änderung wirkt bei der Generierung neuer Chunks.

[Cave Diamonds v0.1.18](../../dist/cave-diamonds-v0.1.18.mcpack) wird mit `python3 -m tools.build_v65 --package` gebaut.
