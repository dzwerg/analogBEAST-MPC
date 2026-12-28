# ANALOGBEAST MPC v0.1.1

Autor **DATENZWERGS EDELSCHROTT**. [Stabiles Release](https://github.com/dzwerg/analogBEAST-MPC/releases/tag/v0.1.1) mit armv7, aarch64 und SHA256SUMS. Der vorhandene Tag fe6e3fc blieb unverändert. Die ältere Testbeschreibung im Tag ist durch die Angaben auf main überholt. Der separate Entwicklungszweig feature/beast-learn ist nicht enthalten.

## Hardware

Der Autor bestätigt v0.1.1 auf MPC Live II (ARM32) mit MPC OS 3.11. Testdatum und Installationsweg sind unbekannt. Daher enthält tested.json kein Datum. Für ARM64 und die neu verpackten Installer ist kein Gerätetest dokumentiert. v0.1.0 wurde ebenfalls auf der Live II getestet.

## Paketierung und Prüfung

Open-MPC mpc-vst-plugins/main bei 03c15b35ede3b81c07b48d1e3a2e5f8a8d2aacab. Aus dem Plugin-Repository mit einem frischen Ausgabeverzeichnis ausführen.

```sh
python3 "$OPEN_MPC/tools/sdk_release.py" dist/analogbeast-0.1.1-mpc.zip --version 0.1.1 --id analogbeast --repo dzwerg/analogBEAST-MPC --license GPL-3.0-only -o build/catalog
for f in build/catalog/*.zip; do python3 "$OPEN_MPC/tools/catalog_check.py" "$f" --catalog; done
python3 tests/touch.py
(cd dist && sha256sum -c SHA256SUMS)
```

Kein Neukompilieren. Bibliotheken, PNGs, TUI, Q-Links und XPL stimmen bytegenau mit dem SDK-Archiv überein. Herstellerkennung dzwerg bleibt erhalten. Der einmalige Upload lief auf release/upload-0.1.1 über [GitHub Actions](https://github.com/dzwerg/analogBEAST-MPC/actions/runs/52196736958). Beide öffentlichen Downloads stimmen mit dist/SHA256SUMS überein und bestanden die Katalogprüfung ohne Warnungen. Touch-Test bestanden.

## Katalog

Registry mit dem Entwurf geprüft (644 Einträge, 0 Probleme). Kein PR und kein Merge. Erst nach Freigabe auf einem Themenzweig ausschließlich release/catalog/plugins/analogbeast.json nach catalog/plugins/analogbeast.json kopieren, tools/catalog_build.py --check-registry erneut ausführen und release/PR.md als Vorlage verwenden. Titelvorschlag „Add ANALOGBEAST (polysynth)“. Die ZIP-Zeitstempel können sich beim erneuten Packen ändern. Die Prüfsummen im Entwurf gelten für die veröffentlichten Dateien.
