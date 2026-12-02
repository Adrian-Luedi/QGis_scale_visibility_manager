# Scale Visibility Manager / Massstabs-Sichtbarkeitsmanager

QGIS plugin for editing scale-dependent visibility (SDV) for map layers and labels in one dockable table.  
QGIS-Plugin zur Bearbeitung der massstabsabhängigen Sichtbarkeit (SDV) von Layern und Beschriftungen in einer andockbaren Tabelle.

**Version:** 1.3.9  
**Requires / Voraussetzung:** QGIS 3.22 or newer / oder neuer  
**Languages / Sprachen:** English, German, French, Italian, Brazilian Portuguese and Spanish. The language follows the QGIS interface language.

## English

### Features

- View all layers in the open QGIS project in one table, including layers within groups.
- **SDV enabled**: Enable or disable scale-dependent visibility for layer geometry.
- **Min / Max**: Edit scale denominators for layer visibility directly.
- **Label SDV enabled**: Enable or disable scale-dependent visibility for labels.
- **Labels Min / Labels Max**: Edit scale limits for simple vector labeling.
- Select multiple layers and set their geometry scale limits together.
- Changes are applied to layers immediately. **Save the QGIS project** to keep them in the project file.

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

## Deutsch

### Funktionen

- Alle Layer des geöffneten QGIS-Projekts in einer Tabelle, auch Layer innerhalb von Gruppen.
- **SDV aktiv**: Massstabsabhängige Sichtbarkeit der Layergeometrie aktivieren/deaktivieren.
- **Min / Max**: Massstabsnenner für die Layer-Sichtbarkeit direkt bearbeiten.
- **SDV Label aktiv**: Massstabsabhängige Sichtbarkeit der Beschriftungen aktivieren/deaktivieren.
- **Labels Min / Labels Max**: Grenzen für einfache Vektor-Beschriftungen bearbeiten.
- Mehrere Layer auswählen und deren Geometrie-Massstabsgrenzen gemeinsam setzen.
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

## Français

### Fonctionnalités

- Afficher toutes les couches du projet QGIS ouvert dans un tableau, y compris celles qui se trouvent dans des groupes.
- **Visibilité selon l’échelle activée** : activer ou désactiver la visibilité de la géométrie selon l’échelle.
- **Min / Max** : modifier directement les dénominateurs d’échelle de visibilité des couches.
- **Visibilité des étiquettes activée** : activer ou désactiver la visibilité des étiquettes selon l’échelle.
- **Min / Max des étiquettes** : modifier les limites d’échelle des étiquettes vectorielles simples.
- Sélectionner plusieurs couches et définir ensemble leurs limites d’échelle géométriques.
- Les modifications sont appliquées immédiatement. **Enregistrer le projet QGIS** pour les conserver.

### Installation

1. Télécharger le fichier ZIP, **sans le décompresser**.
2. Dans QGIS, ouvrir **Extensions → Installer/Gérer les extensions → Installer depuis un ZIP**.
3. Sélectionner le ZIP et activer l’extension.
4. Ouvrir **Scale Visibility Manager** depuis le menu Extensions.

### Convention d’échelle

Saisir des **dénominateurs d’échelle** : `5000` correspond à `1:5 000`. **Min** est la limite quand on dézoome (p. ex. `100000`) et **Max** la limite quand on zoome (p. ex. `5000`). Min doit donc être supérieur ou égal à Max. Ces noms suivent la convention de l’API QGIS.

### Limitations

- La modification de l’échelle des étiquettes est prise en charge uniquement pour les **étiquettes vectorielles simples** (`QgsVectorLayerSimpleLabeling`). Les étiquettes basées sur des règles ne sont pas modifiées.
- Les couches raster ne disposent pas de paramètres d’étiquettes modifiables dans cette extension.
- Après un changement de langue de l’interface QGIS, redémarrer l’extension ou QGIS.

## Italiano

### Funzionalità

- Visualizza in un’unica tabella tutti i layer del progetto QGIS aperto, compresi quelli nei gruppi.
- **Visibilità in base alla scala attiva**: attiva o disattiva la visibilità della geometria in base alla scala.
- **Min / Max**: modifica direttamente i denominatori di scala per la visibilità dei layer.
- **Visibilità etichette attiva**: attiva o disattiva la visibilità delle etichette in base alla scala.
- **Min / Max etichette**: modifica i limiti di scala per le etichette vettoriali semplici.
- Seleziona più layer e imposta insieme i relativi limiti di scala della geometria.
- Le modifiche vengono applicate subito. **Salva il progetto QGIS** per conservarle.

### Installazione

1. Scarica il file ZIP, **senza estrarlo**.
2. In QGIS, apri **Plugin → Gestisci e installa plugin → Installa da ZIP**.
3. Seleziona il file ZIP e attiva il plugin.
4. Apri **Scale Visibility Manager** dal menu Plugin.

### Convenzione della scala

Inserisci i **denominatori di scala**: `5000` indica `1:5.000`. **Min** è il limite quando si riduce lo zoom (ad es. `100000`), mentre **Max** è il limite quando si aumenta lo zoom (ad es. `5000`). Quindi Min deve essere maggiore o uguale a Max. Questi nomi seguono la convenzione dell’API di QGIS.

### Limitazioni

- La modifica della scala delle etichette è supportata solo per le **etichette vettoriali semplici** (`QgsVectorLayerSimpleLabeling`). Le etichette basate su regole non vengono modificate.
- I layer raster non supportano impostazioni delle etichette modificabili in questo plugin.
- Dopo aver cambiato la lingua dell’interfaccia di QGIS, riavvia il plugin o QGIS.

## Português (Brasil)

### Funcionalidades

- Exiba todas as camadas do projeto QGIS aberto em uma única tabela, inclusive as que estão em grupos.
- **Visibilidade por escala ativada**: ative ou desative a visibilidade da geometria por escala.
- **Mín. / Máx.**: edite diretamente os denominadores de escala para a visibilidade das camadas.
- **Visibilidade de rótulos ativada**: ative ou desative a visibilidade dos rótulos por escala.
- **Mín. / Máx. dos rótulos**: edite os limites de escala para rotulagem vetorial simples.
- Selecione várias camadas e defina em conjunto os limites de escala da geometria.
- As alterações são aplicadas imediatamente. **Salve o projeto QGIS** para mantê-las.

### Instalação

1. Baixe o arquivo ZIP, **sem descompactá-lo**.
2. No QGIS, abra **Complementos → Gerenciar e Instalar Complementos → Instalar a partir de ZIP**.
3. Selecione o ZIP e ative o complemento.
4. Abra **Scale Visibility Manager** no menu Complementos.

### Convenção de escala

Insira **denominadores de escala**: `5000` significa `1:5.000`. **Min** é o limite ao afastar o zoom (por exemplo, `100000`), e **Max** é o limite ao aproximar o zoom (por exemplo, `5000`). Portanto, Min deve ser maior ou igual a Max. Esses nomes seguem a convenção da API do QGIS.

### Limitações

- A edição da escala dos rótulos é compatível apenas com **rotulagem vetorial simples** (`QgsVectorLayerSimpleLabeling`). A rotulagem baseada em regras não é modificada.
- Camadas raster não oferecem configurações de rótulos editáveis neste complemento.
- Reinicie o complemento ou o QGIS após alterar o idioma da interface do QGIS.

## Español

### Funciones

- Muestra todas las capas del proyecto QGIS abierto en una tabla, incluidas las que están dentro de grupos.
- **Visibilidad según escala activada**: activa o desactiva la visibilidad de la geometría según la escala.
- **Mín. / Máx.**: edita directamente los denominadores de escala de visibilidad de las capas.
- **Visibilidad de etiquetas activada**: activa o desactiva la visibilidad de las etiquetas según la escala.
- **Mín. / Máx. de etiquetas**: edita los límites de escala para el etiquetado vectorial sencillo.
- Selecciona varias capas y establece a la vez sus límites de escala geométrica.
- Los cambios se aplican de inmediato. **Guarda el proyecto QGIS** para conservarlos.

### Instalación

1. Descarga el archivo ZIP; **no lo descomprimas**.
2. En QGIS, abre **Complementos → Administrar e instalar complementos → Instalar desde ZIP**.
3. Selecciona el ZIP y activa el complemento.
4. Abre **Scale Visibility Manager** desde el menú Complementos.

### Convención de escala

Introduce **denominadores de escala**: `5000` significa `1:5.000`. **Mín.** es el límite al alejar el zoom (p. ej., `100000`), y **Máx.** es el límite al acercarlo (p. ej., `5000`). Por tanto, Mín. debe ser mayor o igual que Máx. Estos nombres siguen la convención de la API de QGIS.

### Limitaciones

- La edición de la escala de etiquetas solo es compatible con el **etiquetado vectorial sencillo** (`QgsVectorLayerSimpleLabeling`). No se modifica el etiquetado basado en reglas.
- Las capas ráster no admiten ajustes de etiquetas editables en este complemento.
- Reinicia el complemento o QGIS después de cambiar el idioma de la interfaz de QGIS.

## AI-Assisted Development / KI-gestützte Entwicklung

**English:** This plugin was developed with the assistance of OpenAI ChatGPT. Its requirements, functionality, and design decisions were defined and guided by a human contributor. The source code is distributed under the GNU General Public License version 2 or later (GPL-2.0-or-later). AI assistance does not alter the licensing terms or obligations associated with third-party components. Rights to distribute the code and author attribution should be verified before public release.

**Deutsch:** Dieses Plugin wurde mit Unterstützung von OpenAI ChatGPT entwickelt. Die Anforderungen, Funktionen und Gestaltungsentscheidungen wurden durch einen menschlichen Mitwirkenden vorgegeben und begleitet. Der Quellcode wird unter der GNU General Public License Version 2 oder neuer (GPL-2.0-or-later) bereitgestellt. Der Einsatz von KI ändert weder die Lizenzbedingungen noch die Verpflichtungen hinsichtlich fremder Codebestandteile. Die erforderlichen Rechte und die Autorenangaben sind vor einer öffentlichen Veröffentlichung zu prüfen.

## License / Lizenz

This project is distributed under the **GNU General Public License, version 2 or (at your option) any later version (GPL-2.0-or-later)**. See [LICENSE](LICENSE) for the full license text. You may use, study, modify, and redistribute the code subject to the GPL's terms, including providing corresponding source code when distributing binaries.

Dieses Projekt wird unter der **GNU General Public License, Version 2 oder (nach Ihrer Wahl) einer späteren Version (GPL-2.0-or-later)** bereitgestellt. Der vollständige Lizenztext steht in [LICENSE](LICENSE). Nutzung, Änderung und Weitergabe sind im Rahmen der GPL gestattet.

**Before publishing / Vor Veröffentlichung:** Confirm that you are entitled to license all included code under GPL-2.0-or-later and replace or confirm the author attribution in `metadata.txt` as appropriate. / Vor einer Veröffentlichung sicherstellen, dass die erforderlichen Rechte zur GPL-Lizenzierung vorliegen, und die Autorenangabe in `metadata.txt` prüfen.
