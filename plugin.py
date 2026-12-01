# SPDX-License-Identifier: GPL-2.0-or-later
# Scale Visibility Manager - QGIS plugin
# Distributed under the GNU General Public License, version 2 or later.

from qgis.PyQt.QtCore import Qt, QTimer, QSettings, QLocale, QSignalBlocker
from qgis.PyQt.QtWidgets import (
    QAction, QDockWidget, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QTableWidget, QTableWidgetItem, QHeaderView, QAbstractItemView,
    QPushButton, QDoubleSpinBox, QCheckBox, QMessageBox, QStyle
)
from qgis.core import QgsProject, QgsVectorLayer, QgsVectorLayerSimpleLabeling, QgsApplication


# The locale follows the language selected in QGIS, not the OS language.
TRANSLATIONS = {
    'de': {
        'title': 'Massstabs-Sichtbarkeit verwalten',
        'menu': '&Massstabs-Sichtbarkeit verwalten',
        'help': 'Massstabsnenner (z. B. 5000 = 1:5 000). Änderungen gelten sofort.',
        'layer': 'Layer', 'sdv': 'SDV aktiv',
        'min': 'Min (herausgezoomt)', 'max': 'Max (hineingezoomt)',
        'label_sdv': 'SDV Label aktiv', 'label_min': 'Labels Min', 'label_max': 'Labels Max',
        'selected_min': 'Auswahl: Min 1:', 'selected_max': 'Max 1:',
        'apply': 'Auf Auswahl anwenden', 'refresh': 'Liste aktualisieren',
        'unsupported': 'Nur einfache Vektor-Beschriftungen werden unterstützt.',
        'unsupported_help': 'Hinweis: Regelbasierte Labels sind nicht direkt bearbeitbar (graue Felder).',
        'invalid_inline': 'Ungültiger Massstabsbereich: Min muss mindestens so gross wie Max sein.',
        'invalid': 'Ungültiger Bereich',
        'invalid_message': 'Der Nenner für Max (hineingezoomt) darf nicht grösser als Min (herausgezoomt) sein.',
        'invalid_label': 'Ungültiger Label-Bereich',
        'invalid_label_message': 'Labels Min (herausgezoomt) muss mindestens so gross wie Labels Max (hineingezoomt) sein.',
        'no_selection': 'Keine Auswahl', 'select_rows': 'Bitte zuerst Layer-Zeilen auswählen.',
        'invalid_batch': 'Der Nenner für Min (herausgezoomt) muss grösser oder gleich Max (hineingezoomt) sein.',
    },
    'en': {
        'title': 'Scale Visibility Manager',
        'menu': '&Scale Visibility Manager',
        'help': 'Scale denominators (e.g. 5000 = 1:5,000). Changes take effect immediately.',
        'layer': 'Layer', 'sdv': 'SDV enabled',
        'min': 'Min (zoomed out)', 'max': 'Max (zoomed in)',
        'label_sdv': 'Label SDV enabled', 'label_min': 'Labels Min', 'label_max': 'Labels Max',
        'selected_min': 'Selection: Min 1:', 'selected_max': 'Max 1:',
        'apply': 'Apply to selection', 'refresh': 'Refresh list',
        'unsupported': 'Only simple vector labeling is supported.',
        'unsupported_help': 'Note: Rule-based labels cannot be edited here (greyed-out fields).',
        'invalid_inline': 'Invalid scale range: Min must be greater than or equal to Max.',
        'invalid': 'Invalid range',
        'invalid_message': 'The Max (zoomed in) denominator must not exceed Min (zoomed out).',
        'invalid_label': 'Invalid label range',
        'invalid_label_message': 'Labels Min (zoomed out) must be at least as large as Labels Max (zoomed in).',
        'no_selection': 'Nothing selected', 'select_rows': 'Please select layer rows first.',
        'invalid_batch': 'Min (zoomed out) must be greater than or equal to Max (zoomed in).',
    },
    'fr': {
        'title': 'Gestion de la visibilité selon l’échelle',
        'menu': '&Visibilité selon l’échelle',
        'help': 'Dénominateurs d’échelle (p. ex. 5000 = 1:5 000). Les modifications sont immédiates.',
        'layer': 'Couche', 'sdv': 'Visibilité selon l’échelle activée',
        'min': 'Min (vue éloignée)', 'max': 'Max (vue rapprochée)',
        'label_sdv': 'Visibilité des étiquettes activée', 'label_min': 'Min des étiquettes', 'label_max': 'Max des étiquettes',
        'selected_min': 'Sélection : min 1:', 'selected_max': 'Max 1 :',
        'apply': 'Appliquer à la sélection', 'refresh': 'Actualiser la liste',
        'unsupported': 'Seules les étiquettes vectorielles simples sont prises en charge.',
        'unsupported_help': 'Remarque : les étiquettes basées sur des règles ne sont pas modifiables ici (champs grisés).',
        'invalid_inline': 'Plage d’échelle incorrecte : le min doit être supérieur ou égal au max.',
        'invalid': 'Plage incorrecte',
        'invalid_message': 'Le dénominateur du max (vue rapprochée) ne doit pas dépasser celui du min (vue éloignée).',
        'invalid_label': 'Plage d’étiquettes incorrecte',
        'invalid_label_message': 'Le min des étiquettes (vue éloignée) doit être supérieur ou égal au max (vue rapprochée).',
        'no_selection': 'Aucune sélection', 'select_rows': 'Sélectionnez d’abord les lignes des couches.',
        'invalid_batch': 'Le min (vue éloignée) doit être supérieur ou égal au max (vue rapprochée).',
    },
    'it': {
        'title': 'Gestore della visibilità in base alla scala',
        'menu': '&Visibilità in base alla scala',
        'help': 'Denominatori di scala (es. 5000 = 1:5.000). Le modifiche sono immediate.',
        'layer': 'Layer', 'sdv': 'Visibilità in base alla scala attiva',
        'min': 'Min (più lontano)', 'max': 'Max (più vicino)',
        'label_sdv': 'Visibilità etichette attiva', 'label_min': 'Min etichette', 'label_max': 'Max etichette',
        'selected_min': 'Selezione: Min 1:', 'selected_max': 'Max 1:',
        'apply': 'Applica alla selezione', 'refresh': 'Aggiorna elenco',
        'unsupported': 'Sono supportate solo le etichette vettoriali semplici.',
        'unsupported_help': 'Nota: le etichette basate su regole non sono modificabili qui (campi disattivati).',
        'invalid_inline': 'Intervallo di scala non valido: Min deve essere maggiore o uguale a Max.',
        'invalid': 'Intervallo non valido',
        'invalid_message': 'Il denominatore di Max (più vicino) non deve superare quello di Min (più lontano).',
        'invalid_label': 'Intervallo etichette non valido',
        'invalid_label_message': 'Min etichette (più lontano) deve essere maggiore o uguale a Max (più vicino).',
        'no_selection': 'Nessuna selezione', 'select_rows': 'Seleziona prima le righe dei layer.',
        'invalid_batch': 'Min (più lontano) deve essere maggiore o uguale a Max (più vicino).',
    },
    'pt_BR': {
        'title': 'Gerenciador de visibilidade por escala',
        'menu': '&Visibilidade por escala',
        'help': 'Denominadores de escala (ex.: 5000 = 1:5.000). As alterações são aplicadas imediatamente.',
        'layer': 'Camada', 'sdv': 'Visibilidade por escala ativada',
        'min': 'Mín. (mais afastado)', 'max': 'Máx. (mais aproximado)',
        'label_sdv': 'Visibilidade de rótulos ativada', 'label_min': 'Mín. dos rótulos', 'label_max': 'Máx. dos rótulos',
        'selected_min': 'Seleção: mín. 1:', 'selected_max': 'Máx. 1:',
        'apply': 'Aplicar à seleção', 'refresh': 'Atualizar lista',
        'unsupported': 'Há suporte apenas para rotulagem vetorial simples.',
        'unsupported_help': 'Nota: rótulos baseados em regras não podem ser editados aqui (campos desativados).',
        'invalid_inline': 'Intervalo de escala inválido: o mín. deve ser maior ou igual ao máx.',
        'invalid': 'Intervalo inválido',
        'invalid_message': 'O denominador do máx. (mais aproximado) não pode ser maior que o do mín. (mais afastado).',
        'invalid_label': 'Intervalo de rótulos inválido',
        'invalid_label_message': 'O mín. dos rótulos (mais afastado) deve ser maior ou igual ao máx. (mais aproximado).',
        'no_selection': 'Nenhuma seleção', 'select_rows': 'Selecione primeiro as linhas das camadas.',
        'invalid_batch': 'O mín. (mais afastado) deve ser maior ou igual ao máx. (mais aproximado).',
    },
    'es': {
        'title': 'Gestor de visibilidad según la escala',
        'menu': '&Visibilidad según la escala',
        'help': 'Denominadores de escala (p. ej., 5000 = 1:5.000). Los cambios se aplican de inmediato.',
        'layer': 'Capa', 'sdv': 'Visibilidad según escala activada',
        'min': 'Mín. (alejado)', 'max': 'Máx. (acercado)',
        'label_sdv': 'Visibilidad de etiquetas activada', 'label_min': 'Mín. etiquetas', 'label_max': 'Máx. etiquetas',
        'selected_min': 'Selección: mín. 1:', 'selected_max': 'Máx. 1:',
        'apply': 'Aplicar a la selección', 'refresh': 'Actualizar lista',
        'unsupported': 'Solo se admite el etiquetado vectorial sencillo.',
        'unsupported_help': 'Nota: las etiquetas basadas en reglas no se pueden editar aquí (campos desactivados).',
        'invalid_inline': 'Rango de escala no válido: el mín. debe ser mayor o igual que el máx.',
        'invalid': 'Rango no válido',
        'invalid_message': 'El denominador del máx. (acercado) no puede superar el del mín. (alejado).',
        'invalid_label': 'Rango de etiquetas no válido',
        'invalid_label_message': 'El mín. de etiquetas (alejado) debe ser mayor o igual que el máx. (acercado).',
        'no_selection': 'Ninguna selección', 'select_rows': 'Selecciona primero las filas de las capas.',
        'invalid_batch': 'El mín. (alejado) debe ser mayor o igual que el máx. (acercado).',
    },
}


def qgis_language():
    settings = QSettings()
    # QGIS stores its explicit language override in locale/userLocale.
    override = settings.value('locale/overrideFlag', False, type=bool)
    if override:
        locale = settings.value('locale/userLocale', '', type=str)
    else:
        locale = QgsApplication.locale() or QLocale.system().name()
    normalized = str(locale).lower().replace('-', '_')
    language = normalized.split('_')[0]
    if language == 'pt' and normalized.startswith('pt_br'):
        return 'pt_BR'
    return language if language in TRANSLATIONS else 'en'


class ScaleVisibilityManager:
    def __init__(self, iface):
        self.iface = iface
        self.action = None
        self.dock = None
        self.table = None
        self._refreshing = False
        self._language = qgis_language()
        self._connections = []
        self._layer_connections = {}
        self._width_timer = QTimer()
        self._width_timer.setSingleShot(True)
        self._width_timer.timeout.connect(self._save_column_widths)
        self._timer = QTimer()
        self._timer.setSingleShot(True)
        self._timer.timeout.connect(self.refresh)

    def tr(self, key):
        return TRANSLATIONS[self._language][key]

    def initGui(self):
        icon = self.iface.mainWindow().style().standardIcon(QStyle.StandardPixmap.SP_FileDialogDetailedView)
        self.action = QAction(icon, self.tr('title'), self.iface.mainWindow())
        self.action.triggered.connect(self.show_dock)
        self.iface.addPluginToMenu(self.tr('menu'), self.action)
        self.iface.addToolBarIcon(self.action)
        project = QgsProject.instance()
        for signal in (project.layersAdded, project.layersRemoved, project.layerTreeRoot().visibilityChanged):
            try:
                signal.connect(self.schedule_refresh)
                self._connections.append(signal)
            except (AttributeError, TypeError):
                pass
        self._sync_layer_signals()
        project.cleared.connect(self.schedule_refresh)
        self._connections.append(project.cleared)

    def unload(self):
        self._timer.stop()
        self._width_timer.stop()
        self._disconnect_layer_signals()
        for signal in self._connections:
            try:
                signal.disconnect(self.schedule_refresh)
            except (RuntimeError, TypeError):
                pass
        self._connections.clear()
        if self.dock:
            self._save_column_widths()
            self.iface.removeDockWidget(self.dock)
            self.dock.deleteLater()
            self.dock = None
        if self.action:
            self.iface.removePluginMenu(self.tr('menu'), self.action)
            self.iface.removeToolBarIcon(self.action)
            self.action.deleteLater()

    def _disconnect_layer_signals(self):
        for connections in self._layer_connections.values():
            for signal, callback in connections:
                try:
                    signal.disconnect(callback)
                except (RuntimeError, TypeError):
                    pass
        self._layer_connections.clear()

    def _sync_layer_signals(self):
        layers = QgsProject.instance().mapLayers()
        for lid in list(self._layer_connections):
            if lid not in layers:
                for signal, callback in self._layer_connections.pop(lid):
                    try:
                        signal.disconnect(callback)
                    except (RuntimeError, TypeError):
                        pass
        for lid, layer in layers.items():
            if lid in self._layer_connections:
                continue
            connections = []
            for name in ('nameChanged', 'scaleRangeChanged', 'scaleBasedVisibilityChanged',
                         'labelingChanged', 'labelsEnabledChanged'):
                signal = getattr(layer, name, None)
                if signal is not None:
                    try:
                        signal.connect(self.schedule_refresh)
                        connections.append((signal, self.schedule_refresh))
                    except (AttributeError, TypeError):
                        pass
            self._layer_connections[lid] = connections

    def schedule_refresh(self, *args):
        if not self._refreshing:
            self._timer.start(200)

    def show_dock(self):
        language = qgis_language()
        if language != self._language:
            self._language = language
            self.action.setText(self.tr('title'))
            if self.dock is not None:
                self._save_column_widths()
                self.iface.removeDockWidget(self.dock)
                self.dock.deleteLater()
                self.dock = None
        if self.dock is None:
            self._create_dock()
        self.refresh()
        self.dock.show()
        self.dock.raise_()

    def _create_dock(self):
        self.dock = QDockWidget(self.tr('title'), self.iface.mainWindow())
        self.dock.setObjectName('ScaleVisibilityManagerDock')
        root = QWidget()
        layout = QVBoxLayout(root)
        layout.addWidget(QLabel(self.tr('help')))
        layout.addWidget(QLabel(self.tr('unsupported_help')))
        self.table = QTableWidget(0, 7)
        self.table.setHorizontalHeaderLabels([self.tr(k) for k in ('layer', 'sdv', 'min', 'max', 'label_sdv', 'label_min', 'label_max')])
        # All columns are resizable by dragging the header separators.
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Interactive)
        header.setStretchLastSection(False)
        defaults = (230, 105, 115, 115, 155, 115, 115)
        settings = QSettings()
        for col, default in enumerate(defaults):
            saved = settings.value('ScaleVisibilityManager/column_width_{}'.format(col), default, type=int)
            self.table.setColumnWidth(col, max(45, min(saved, 2000)))
        header.sectionResized.connect(self._column_resized)
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SelectionMode.ExtendedSelection)
        self.table.setAlternatingRowColors(True)
        layout.addWidget(self.table)
        self.short_layer_name = QCheckBox('Short Layer Name')
        self.short_layer_name.toggled.connect(self.refresh)
        controls = QHBoxLayout()
        controls.addWidget(QLabel(self.tr('selected_min')))
        self.batch_min = self._spin(100000)
        controls.addWidget(self.batch_min)
        controls.addWidget(QLabel(self.tr('selected_max')))
        self.batch_max = self._spin(5000)
        controls.addWidget(self.batch_max)
        apply_btn = QPushButton(self.tr('apply'))
        apply_btn.clicked.connect(self.apply_selected)
        controls.addWidget(apply_btn)
        layout.addLayout(controls)
        refresh_btn = QPushButton(self.tr('refresh'))
        refresh_btn.clicked.connect(self.refresh)
        refresh_row = QHBoxLayout()
        refresh_row.addWidget(self.short_layer_name)
        refresh_row.addStretch(1)
        refresh_row.addWidget(refresh_btn, 1)
        layout.addLayout(refresh_row)
        self.dock.setWidget(root)
        self.iface.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.dock)

    def _column_resized(self, column, old_size, new_size):
        self._width_timer.start(400)

    def _save_column_widths(self):
        if self.table is None:
            return
        settings = QSettings()
        for col in range(self.table.columnCount()):
            settings.setValue('ScaleVisibilityManager/column_width_{}'.format(col), self.table.columnWidth(col))

    def _spin(self, value):
        spin = QDoubleSpinBox()
        spin.setDecimals(0)
        spin.setRange(0, 1000000000000)
        spin.setSingleStep(1000)
        spin.setValue(value)
        spin.setProperty("last_displayed_value", spin.value())
        spin.setGroupSeparatorShown(True)
        spin.setMinimumWidth(120)
        return spin

    def _commit_spin(self, widget, setter):
        """Avoid writing a rounded display value when nothing was edited."""
        value = widget.value()
        previous = widget.property("last_displayed_value")
        if previous is not None and value == previous:
            return
        setter(value)
        if not widget.property("invalid"):
            widget.setProperty("last_displayed_value", value)

    def _layers_in_tree(self):
        from qgis.core import QgsLayerTreeLayer
        for node in QgsProject.instance().layerTreeRoot().findLayers():
            if isinstance(node, QgsLayerTreeLayer) and node.layer():
                yield node.layer(), node

    def refresh(self):
        if self.table is None or self._refreshing:
            return
        self._refreshing = True
        try:
            self._sync_layer_signals()
            selected_ids = set()
            for idx in self.table.selectionModel().selectedRows():
                item = self.table.item(idx.row(), 0)
                if item:
                    selected_ids.add(item.data(Qt.ItemDataRole.UserRole))
            self.table.setRowCount(0)
            for layer, node in self._layers_in_tree():
                try:
                    self._add_layer_row(layer, node)
                except (RuntimeError, AttributeError, ValueError) as exc:
                    # A malformed or deleted layer must not freeze the entire dock.
                    QgsApplication.messageLog().logMessage(str(exc), 'Scale Visibility Manager', level=1)
            for row in range(self.table.rowCount()):
                item = self.table.item(row, 0)
                if item and item.data(Qt.ItemDataRole.UserRole) in selected_ids:
                    self.table.selectRow(row)
        finally:
            self._refreshing = False

    def _add_layer_row(self, layer, node):
        row = self.table.rowCount()
        self.table.insertRow(row)
        groups = []
        parent = node.parent()
        while parent is not None and parent != QgsProject.instance().layerTreeRoot():
            groups.insert(0, parent.name())
            parent = parent.parent()
        full_path = ' / '.join(groups + [layer.name()])
        if self.short_layer_name.isChecked():
            display_path = ' / '.join([group[:5] for group in groups] + [layer.name()[:10]])
        else:
            display_path = full_path
        item = QTableWidgetItem(display_path)
        item.setData(Qt.ItemDataRole.UserRole, layer.id())
        item.setToolTip('{}\n{}'.format(full_path, layer.id()))
        item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
        self.table.setItem(row, 0, item)
        enabled = QCheckBox()
        enabled.setChecked(layer.hasScaleBasedVisibility())
        enabled.stateChanged.connect(lambda state, lid=layer.id(): self.set_enabled(lid, state == int(Qt.CheckState.Checked)))
        self.table.setCellWidget(row, 1, self._center_checkbox(enabled))
        minimum = self._spin(layer.minimumScale())
        maximum = self._spin(layer.maximumScale())
        minimum.editingFinished.connect(lambda lid=layer.id(), w=minimum: self._commit_spin(w, lambda v: self.set_bound(lid, 'min', v)))
        maximum.editingFinished.connect(lambda lid=layer.id(), w=maximum: self._commit_spin(w, lambda v: self.set_bound(lid, 'max', v)))
        self.table.setCellWidget(row, 2, minimum)
        self.table.setCellWidget(row, 3, maximum)
        label_supported = isinstance(layer, QgsVectorLayer) and isinstance(layer.labeling(), QgsVectorLayerSimpleLabeling)
        label_toggle = QCheckBox()
        label_toggle.setEnabled(label_supported)
        label_min = self._spin(0)
        label_max = self._spin(0)
        label_min.setEnabled(label_supported)
        label_max.setEnabled(label_supported)
        if label_supported:
            settings = layer.labeling().settings()
            label_toggle.setChecked(bool(layer.labelsEnabled() and settings.scaleVisibility))
            label_min.setValue(settings.minimumScale)
            label_max.setValue(settings.maximumScale)
            label_toggle.stateChanged.connect(lambda state, lid=layer.id(): self.set_label_enabled(lid, state == int(Qt.CheckState.Checked)))
            label_min.editingFinished.connect(lambda lid=layer.id(), w=label_min: self._commit_spin(w, lambda v: self.set_label_bounds(lid, 'min', v)))
            label_max.editingFinished.connect(lambda lid=layer.id(), w=label_max: self._commit_spin(w, lambda v: self.set_label_bounds(lid, 'max', v)))
        else:
            label_toggle.setToolTip(self.tr('unsupported'))
            label_min.setToolTip(self.tr('unsupported'))
            label_max.setToolTip(self.tr('unsupported'))
        self.table.setCellWidget(row, 4, self._center_checkbox(label_toggle))
        self.table.setCellWidget(row, 5, label_min)
        self.table.setCellWidget(row, 6, label_max)

    def _mark_invalid(self, widget):
        widget.setProperty('invalid', True)
        widget.setStyleSheet('QDoubleSpinBox { border: 2px solid #c62828; }')
        widget.setToolTip(self.tr('invalid_inline'))

    @staticmethod
    def _clear_invalid(widget):
        widget.setProperty('invalid', False)
        widget.setStyleSheet('')
        widget.setToolTip('')

    def _changed(self):
        QgsProject.instance().setDirty(True)
        self.iface.mapCanvas().refresh()

    @staticmethod
    def _center_checkbox(checkbox):
        """Center a checkbox in its table cell without changing its signal handling."""
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addStretch(1)
        layout.addWidget(checkbox)
        layout.addStretch(1)
        return container

    def _layer(self, lid):
        return QgsProject.instance().mapLayer(lid)

    def set_enabled(self, lid, enabled):
        if self._refreshing:
            return
        layer = self._layer(lid)
        if layer and layer.hasScaleBasedVisibility() != enabled:
            layer.setScaleBasedVisibility(enabled)
            layer.triggerRepaint()
            self._changed()

    def set_bound(self, lid, which, value):
        if self._refreshing:
            return
        layer = self._layer(lid)
        row = self._row_for(lid)
        if not layer or row < 0:
            return
        current = layer.minimumScale() if which == 'min' else layer.maximumScale()
        widget = self.table.cellWidget(row, 2 if which == 'min' else 3)
        if abs(current - value) < 0.0000005:
            self._clear_invalid(widget)
            return
        other = layer.maximumScale() if which == 'min' else layer.minimumScale()
        far, near = (value, other) if which == 'min' else (other, value)
        if far != 0 and near > far:
            self._mark_invalid(widget)
            return
        self._clear_invalid(widget)
        if which == 'min':
            layer.setMinimumScale(value)
        else:
            layer.setMaximumScale(value)
        layer.triggerRepaint()
        self._changed()

    def _label_settings(self, lid):
        layer = self._layer(lid)
        if isinstance(layer, QgsVectorLayer) and isinstance(layer.labeling(), QgsVectorLayerSimpleLabeling):
            return layer, layer.labeling().settings()
        return None, None

    def _save_label_settings(self, layer, settings):
        layer.setLabeling(QgsVectorLayerSimpleLabeling(settings))
        layer.triggerRepaint()
        QgsProject.instance().setDirty(True)
        self.iface.mapCanvas().refresh()

    def set_label_enabled(self, lid, enabled):
        if self._refreshing:
            return
        layer, settings = self._label_settings(lid)
        if layer is None:
            return
        if settings.scaleVisibility == enabled and (not enabled or layer.labelsEnabled()):
            return
        if enabled and not layer.labelsEnabled():
            layer.setLabelsEnabled(True)
        settings.scaleVisibility = enabled
        self._save_label_settings(layer, settings)

    def set_label_bounds(self, lid, which, value):
        if self._refreshing:
            return
        layer, settings = self._label_settings(lid)
        row = self._row_for(lid)
        if layer is None or row < 0:
            return
        current = settings.minimumScale if which == 'min' else settings.maximumScale
        widget = self.table.cellWidget(row, 5 if which == 'min' else 6)
        if abs(current - value) < 0.0000005:
            self._clear_invalid(widget)
            return
        other = settings.maximumScale if which == 'min' else settings.minimumScale
        far, near = (value, other) if which == 'min' else (other, value)
        if far != 0 and near > far:
            self._mark_invalid(widget)
            return
        self._clear_invalid(widget)
        if which == 'min':
            settings.minimumScale = value
        else:
            settings.maximumScale = value
        self._save_label_settings(layer, settings)

    def _row_for(self, lid):
        for row in range(self.table.rowCount()):
            if self.table.item(row, 0).data(Qt.ItemDataRole.UserRole) == lid:
                return row
        return -1

    def apply_selected(self):
        rows = sorted({idx.row() for idx in self.table.selectionModel().selectedRows()})
        if not rows:
            QMessageBox.information(self.dock, self.tr('no_selection'), self.tr('select_rows'))
            return
        far, near = self.batch_min.value(), self.batch_max.value()
        if far != 0 and near > far:
            QMessageBox.warning(self.dock, self.tr('invalid'), self.tr('invalid_batch'))
            return
        for row in rows:
            lid = self.table.item(row, 0).data(Qt.ItemDataRole.UserRole)
            layer = self._layer(lid)
            if layer:
                layer.setMaximumScale(near)
                layer.setMinimumScale(far)
                layer.setScaleBasedVisibility(True)
                layer.triggerRepaint()
        self._changed()
        self.refresh()
