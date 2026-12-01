# Scale Visibility Manager / Massstabs-Sichtbarkeitsmanager

QGIS plugin for editing scale-dependent visibility (SDV) for map layers and labels in one dockable table.  
QGIS-Plugin zur Bearbeitung der massstabsabhängigen Sichtbarkeit (SDV) von Layern und Beschriftungen in einer andockbaren Tabelle.

**Version:** 1.3.0  
**Requires / Voraussetzung:** QGIS 3.22 or newer / oder neuer  
**Languages / Sprachen:** German and English; selected from the QGIS interface language (other languages fall back to English).

## Deutsch

### Funktionen

- Alle Layer des geöffneten QGIS-Projekts in einer Tabelle, auch Layer innerhalb von Gruppen.
- **SDV aktiv**: Massstabsabhängige Sichtbarkeit der Layergeometrie aktivieren/deaktivieren.
- **Min / Max**: Massstabsnenner für die Layer-Sichtbarkeit direkt bearbeiten.
- **SDV Label aktiv**: Massstabsabhängige Sichtbarkeit der Beschriftungen aktivieren/deaktivieren.
- **Labels Min / Labels Max**: Grenzen für einfache Vektor-Beschriftungen bearbeiten.
- Mehrere Layer auswählen und deren Geometrie-Massstabsgrenzen gemeinsam setzen.
- Spaltenbreiten per Maus anpassen; sie werden in den QGIS-Einstellungen gespeichert.
- Checkboxen in den SDV-Spalten zentriert.
- Layerpfade mit Gruppen zur Unterscheidung gleichnamiger Layer.
- Präzise Massstabseingaben (6 Dezimalstellen); unveränderte Werte werden nicht geschrieben.
- Ungültige Eingaben werden rot markiert, ohne modalen Dialog.
- Aktualisierung bei Layer-Umbenennung und Änderungen der Massstabsgrenzen.
- Änderungen werden unmittelbar auf die Layer angewendet. Das QGIS-Projekt anschliessend speichern, damit sie dauerhaft im Projekt erhalten bleiben.

### Installation

1. ZIP-Datei herunterladen, **nicht entpacken**.
2. QGIS öffnen: **Erweiterungen → Erweiterungen verwalten und installieren → Aus ZIP installieren**.
3. ZIP-Datei auswählen und Plugin aktivieren.
4. **Scale Visibility Manager** im Erweiterungsmenü öffnen.

### Massstabslogik

Die Werte sind **Nenner**: `5000` bedeutet `1:5'000`. **Min** bezeichnet die herausgezoomte Grenze (z. B. `100000`), **Max** die hineingezoomte Grenze (z. B. `5000`). Daher muss Min mindestens so gross wie Max sein. Die Spaltennamen folgen der QGIS-API und sind nicht nach der numerischen Grösse sortiert.

### Einschränkungen

- Die Label-Massstabssteuerung unterstützt **einfache Vektor-Beschriftung** (`QgsVectorLayerSimpleLabeling`). Regelbasierte Beschriftungen werden nicht über die Label-Spalten geändert.
- Rasterlayer haben keine bearbeitbaren Label-Einstellungen.
- Änderungen der QGIS-Oberflächensprache werden nach einem Neustart des Plugins bzw. QGIS übernommen.
- Das Plugin wurde auf Python-Syntax und ZIP-Struktur geprüft, jedoch nicht innerhalb einer laufenden QGIS-Installation getestet.

## English

### Features

- View project layers, including layers nested in groups, in one dockable table.
- Toggle **SDV enabled** for layer geometry.
- Edit layer **Min / Max** scale denominators directly.
- Toggle **Label SDV enabled** and edit **Labels Min / Labels Max** for simple vector labeling.
- Select multiple layers to apply common geometry scale limits.
- Resize columns by dragging their headers; widths persist in QGIS settings.
- Centered checkboxes for SDV controls.
- Layer paths include group names to distinguish duplicate layer names.
- Precise scale input (6 decimal places); unchanged values are not written.
- Invalid entries are marked in red without a modal dialog.
- Refreshes on layer renaming and scale-range changes.
- Changes apply immediately to layers. **Save the QGIS project** to persist them in the project file.

### Installation

1. Download the ZIP file; **do not unzip** it.
2. In QGIS, open **Plugins → Manage and Install Plugins → Install from ZIP**.
3. Select the ZIP and enable the plugin.
4. Open **Scale Visibility Manager** from the Plugins menu.

### Scale convention

Enter **scale denominators**: `5000` means `1:5,000`. **Min** is the zoomed-out limit (e.g. `100000`); **Max** is the zoomed-in limit (e.g. `5000`). Thus Min must be greater than or equal to Max. These names follow QGIS's API convention.

### Limitations

- Label scale editing is supported for **simple vector labeling** (`QgsVectorLayerSimpleLabeling`) only; rule-based labeling is not modified.
- Raster layers do not support editable label settings in this plugin.
- Restart the plugin or QGIS after changing the QGIS interface language.
- Python syntax and ZIP structure have been checked; runtime testing in QGIS has not been performed.

## KI-gestützte Entwicklung / AI-Assisted Development

**Deutsch:** Dieses Plugin wurde mit Unterstützung von OpenAI ChatGPT entwickelt. Die Anforderungen, Funktionen und Gestaltungsentscheidungen wurden durch einen menschlichen Mitwirkenden vorgegeben und begleitet. Der Quellcode wird unter der GNU General Public License Version 2 oder neuer (GPL-2.0-or-later) bereitgestellt. Der Einsatz von KI ändert weder die Lizenzbedingungen noch die Verpflichtungen hinsichtlich fremder Codebestandteile. Die erforderlichen Rechte und die Autorenangaben sind vor einer öffentlichen Veröffentlichung zu prüfen.

**English:** This plugin was developed with the assistance of OpenAI ChatGPT. Its requirements, functionality, and design decisions were defined and guided by a human contributor. The source code is distributed under the GNU General Public License version 2 or later (GPL-2.0-or-later). AI assistance does not alter the licensing terms or obligations associated with third-party components. Rights to distribute the code and author attribution should be verified before public release.

## License / Lizenz

This project is distributed under the **GNU General Public License, version 2 or (at your option) any later version (GPL-2.0-or-later)**. See [LICENSE](LICENSE) for the full license text. You may use, study, modify, and redistribute the code subject to the GPL's terms, including providing corresponding source code when distributing binaries.

Dieses Projekt wird unter der **GNU General Public License, Version 2 oder (nach Ihrer Wahl) einer späteren Version (GPL-2.0-or-later)** bereitgestellt. Der vollständige Lizenztext steht in [LICENSE](LICENSE). Nutzung, Änderung und Weitergabe sind im Rahmen der GPL gestattet.

**Before publishing / Vor Veröffentlichung:** Confirm that you are entitled to license all included code under GPL-2.0-or-later and replace or confirm the author attribution in `metadata.txt` as appropriate. / Vor einer Veröffentlichung sicherstellen, dass die erforderlichen Rechte zur GPL-Lizenzierung vorliegen, und die Autorenangabe in `metadata.txt` prüfen.
