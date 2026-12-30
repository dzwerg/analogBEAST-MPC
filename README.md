# ANALOGBEAST MPC · 0.1.3

## 0.1.3 · MOVE Factory v1

32 MOVE-Presets ergänzen die sieben bisherigen Sounds. Das gemeinsame ZIP enthält ARM32 und ARM64. Den Plugin-Ordner direkt nach VST2 Plugins kopieren. Alle 39 XPL wurden aus dem ZIP dekodiert und geprüft. Die Angaben zu getrennten Archiven unten betreffen 0.1.2.


**DATENZWERGS EDELSCHROTT** · [Release v0.1.3](https://github.com/dzwerg/analogBEAST-MPC/releases/tag/v0.1.3) · GPL-3.0-only

Die unveränderte v0.1.1-Klangerzeugung wurde am 25., 26. und 28.12.2026 auf MPC Live II (ARM32), MPC OS 3.11, vom Autor getestet. v0.1.2 ist ausschließlich eine Neuverpackung mit GPL- und SDK-Lizenztext sowie aktualisierten Paketmetadaten. Beide Installer wurden offline geprüft; kein separater Gerätetest von v0.1.2 und kein ARM64-Gerätetest.

Für Live II das armv7-ZIP wählen, für Gen2 aarch64. Prüfsummen stehen in SHA256SUMS. Bei manueller Installation den Ordner aus `portable/` verwenden. Im kombinierten SDK-ZIP liegt er direkt im Archiv.

## Installation auf der Live II

1. MPC OS **3.10.1 oder neuer** verwenden. Unter **Preferences → Enhancements (Beta)** zuerst **Enable Enhancements**, dann **External Plugin Support** einschalten.
2. ZIP entpacken. Den vollständigen Ordner `dzwerg - VST - ANALOGBEAST` unverändert in `VST2 Plugins` auf der obersten Ebene einer SD-Karte oder eines USB-Laufwerks kopieren. Die Datei muss unter `VST2 Plugins/dzwerg - VST - ANALOGBEAST/plugin.json` liegen.
3. Medium anschließen und bei Bedarf neu starten. Auf einer Plugin-Spur unter **External Plugins** das Instrument auswählen. Mit niedriger Abhörlautstärke beginnen. 39 Werksklänge stehen im MPC-Preset-Browser.
4. Zum Entfernen bei geschlossener Session nur den Plugin-Ordner vom Medium nehmen. Eigene Presets separat sichern.

Das [offizielle SDK 1.2](https://github.com/inmusic-software/mpc-plugin-builder-sdk/tree/0e1866d2bb7d7527b4a1bde532aa754516bd0544) dokumentiert Live II als ARM32 in docs/building.md und docs/plugin-folder-format.md. Eine Statuszeile im Build nennt sie abweichend unter ARM64. Beide Bibliotheken sind enthalten. Das Instrument läuft nicht auf MPC Sample.

## Bedienung

![Filter-Seite im SDK](FILTER.png)

Pro Zeile eine Bank mit vier Q-Links. OSC steuert beide Oszillatoren, MIX die Pegel, Sub, Obertöne, Unison und Glide. FILTER enthält die zehn Filter und die Filterhüllkurve. MOD bietet zwei Modulationswege. AMP enthält die Lautstärkehüllkurve. **Der Würfel unten rechts** erzeugt auf jeder Seite pro Druck einen Klang. Die Seite bleibt geöffnet. Den aktuellen Klang vorher sichern. Die Amp-Zeiten verwenden WEB-Rohwerte, bei Release bedeutet ein größerer Wert eine kürzere Zeit. Pitch Bend umfasst ±2 Halbtöne, CC1 erhöht Vibrato. Velocity wirkt linear auf den Pegel.

### Warum der Würfel im Fußbereich sitzt

SDK 1.2 beschreibt in [ui-reference.md](https://github.com/inmusic-software/mpc-plugin-builder-sdk/blob/0e1866d2bb7d7527b4a1bde532aa754516bd0544/docs/ui-reference.md) die Funktionstasten über `tabName`, `fnKeyIndex` und `fnKeySubIndex`. Für die Tab-Leiste fehlt ein Handler für freie Aktionen. Ein sechster Tab würde die Seite wechseln. Daher ergänzt touch.py jede Seite um denselben Touch-Button mit dem WEB-Würfel. `ResetOnGestureEnd/Parameter 43` setzt den internen Auslöser beim Loslassen zurück. Er ist von Q-Links und Automation ausgenommen. Der Host erhält alle 43 Werte und eine Anzeigeaktualisierung.

Die Touch-Seiten verwenden das WEB-Zeichen, helle Flächen, orange Akzente und einen eigenen Reglerfilm. Die Schalter basieren auf den SDK-Widgets. Presetwahl über den Host. Für Live-Oszilloskop und Spektrum wurde in der dokumentierten TUI keine Schnittstelle für den Audiopuffer gefunden.

## Build und Test

Getestet unter Linux mit Git, Node 24, Python 3 mit venv und pip sowie C++17 für den Vergleich. Der erste Build lädt das festgelegte SDK und Zig 0.17.1. Ein vorhandener SDK-Checkout kann über MPC_SDK angegeben werden. Die fertigen PNGs liegen im Repo. Nur zur Neuzeichnung mit skin.py werden Pillow und DejaVu Sans Bold gebraucht.

```sh
./build.sh
git clone --depth 1 --branch v1.4.0 https://github.com/dzwerg/analogBEAST-field.git ../field-reference
tests/check.sh ../field-reference
# Nur Randomizer und Paket prüfen
c++ -std=c++17 -I.sdk/framework tests/random.cpp -o build/random
build/random
python3 tests/touch.py
python3 .sdk/tools/preview_ui.py .
```

Das SDK erzeugt das Installationsarchiv in dist/. Zeitstempel in ZIP und XPL können sich ändern. generate.js erzeugt ui.json, src/params.inc und die Werksbank bei jedem Build neu.

## Presets tauschen

Nach dem Build auf dem Rechner einzelne JSON-Patches oder eigene MPC-XPL-Dateien konvertieren. Der Zielpfad muss neu sein.

```sh
python3 exchange.py xpl klang.json klang.xpl
python3 exchange.py web klang.xpl klang-web.json
python3 exchange.py field klang.xpl klang-field.json
```

Für die MPC die XPL-Datei in den Unterordner Presets des installierten Plugins kopieren und neu laden. Eigene auf der MPC gespeicherte XPL-Dateien liegen unter Plugin Presets. Der Konverter überträgt die 43 Klangwerte. Der alte EG-Reset-Platz bleibt null. Host-FX, externe LFO-Einstellungen und sonstige FIELD-Metadaten werden nicht mitgeführt. Beim FIELD-Export begrenzt WEB Volume nach unten auf 3276. Keine direkte JSON-Auswahl auf der MPC.

## Herkunft und Prüfumfang

- GPL-3.0-only. src/field.h und src/dsp.h stammen aus [FIELD v1.4.0](https://github.com/dzwerg/analogBEAST-field/tree/515e99d81799f1aa52d0da82cfc068a1face728b/analogbeast_field). Pro Instanz eigener Arbeitsspeicher und sechs Stimmen. Der Adapter ersetzt die OP-1-Schnittstelle. Der Festkommakern läuft mit 88,2 kHz und 128 Samples pro Block.
- [WEB](https://github.com/dzwerg/analogBEAST-WEB/tree/014fafe2117c7c902d834478d1a2a4cb2924c85a/public) liefert die drei JS-Module in web/, das Logo und die Vorlage für Amp-ADSR, Random und 32-Tap-Resampling in src/Beast.cpp. Das SDK-Framework steht unter MIT, siehe SDK-LICENSE.
- SDK-Validierung ohne Fehler und Warnungen. Fünf Touch-Seiten und Q-Link-Zuordnungen. Vergleich aus v0.1.0 mit 409.600 identischen Samples vor Amp und Resampling bei zehn Filtertypen × fünf Wellenformen × 64 Blöcken. Acht FIELD → XPL → WEB → XPL → FIELD-Rundläufe mit identischen Werten. Die Tests vergleichen keine analogen Geräteausgänge.
- Native Host-Tests bei 44,1, 48 und 96 kHz prüfen sechs Stimmen, MIDI, Stereoausgang, Release und Random. Keine Speicherreservierung im eigenen Audiopfad. MIDI greift am nächsten FIELD-Block, bis zu rund 1,45 ms später.
- **Live-II-Test für v0.1.1** Auf jeder Seite einmal tippen und länger halten. Jeweils nur ein neuer Klang, kein Tab-Wechsel. Zweimal schnell tippen und die Regleranzeigen prüfen.
