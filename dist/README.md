# Aktuelle Paketversion

[Cave Diamonds v0.1.18](cave-diamonds-v0.1.18.mcpack) enthält V65 mit überwiegend drei oder vier Erzblöcken pro Ozeanader. Der [Testbericht](../experiments/balance-v65/README.md) beschreibt den Vergleich mit v0.1.17.

Erzeugung mit `python3 -m tools.build_v65 --package`. Der Builder überschreibt keine vorhandene Paketdatei. Vor einem Update auf einer bestehenden Welt eine Sicherung erstellen.

Hier liegt genau eine `.mcpack`. Bei jeder neuen festen Version das bisherige Paket nach `data/package-archive/` verschieben, die neue Datei in `.gitignore` freigeben und zusammen mit dem Quellstand committen und pushen. Diesen Verweis, den Verweis in der Projekt-README und die Paketprüfung auf die neue Version umstellen. Bereits veröffentlichte Pakete sind im Git-Verlauf verfügbar. Die Builder früherer Versionen schreiben ins lokale Archiv.
