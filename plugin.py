# SPDX-License-Identifier: GPL-2.0-or-later
# Scale Visibility Manager - QGIS plugin
# Distributed under the GNU General Public License, version 2 or later.

from qgis.PyQt.QtCore import Qt, QTimer, QSettings, QLocale
from qgis.PyQt.QtWidgets import (
    QAction, QDockWidget, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QTableWidget, QTableWidgetItem, QHeaderView, QAbstractItemView,
    QPushButton, QDoubleSpinBox, QCheckBox, QMessageBox
)
from qgis.core import QgsProject, QgsMapLayer, QgsVectorLayer, QgsVectorLayerSimpleLabeling, QgsApplication


# The locale follows the language selected in QGIS, not the OS language.
TRANSLATIONS = {
    'de': {
        'title': 'Massstabs-Sichtbarkeit verwalten',
        'help': 'Massstabsnenner (z. B. 5000 = 1:5 000). Änderungen gelten sofort.',
        'layer': 'Layer', 'sdv': 'SDV aktiv',
        'min': 'Min (herausgezoomt)', 'max': 'Max (hineingezoomt)',
        'label_sdv': 'SDV Label aktiv', 'label_min': 'Labels Min', 'label_max': 'Labels Max',
        'selected_min': 'Auswahl: Min 1:', 'selected_max': 'Max 1:',
        'apply': 'Auf Auswahl anwenden', 'refresh': 'Liste aktualisieren',
        'unsupported': 'Nur einfache Vektor-Beschriftungen werden unterstützt.',
        'invalid': 'Ungültiger Bereich',
        'invalid_message': 'Der Nenner für Max (hineingezoomt) darf nicht grösser als Min (herausgezoomt) sein.',
        'invalid_label': 'Ungültiger Label-Bereich',
        'invalid_label_message': 'Labels Min (herausgezoomt) muss mindestens so gross wie Labels Max (hineingezoomt) sein.',
        'no_selection': 'Keine Auswahl', 'select_rows': 'Bitte zuerst Layer-Zeilen auswählen.',
        'invalid_batch': 'Der Nenner für Min (herausgezoomt) muss grösser oder gleich Max (hineingezoomt) sein.',
    },
    'en': {
        'title': 'Scale Visibility Manager',
        'help': 'Scale denominators (e.g. 5000 = 1:5,000). Changes take effect immediately.',
        'layer': 'Layer', 'sdv': 'SDV enabled',
        'min': 'Min (zoomed out)', 'max': 'Max (zoomed in)',
        'label_sdv': 'Label SDV enabled', 'label_min': 'Labels Min', 'label_max': 'Labels Max',
        'selected_min': 'Selection: Min 1:', 'selected_max': 'Max 1:',
        'apply': 'Apply to selection', 'refresh': 'Refresh list',
        'unsupported': 'Only simple vector labeling is supported.',
        'invalid': 'Invalid range',
        'invalid_message': 'The Max (zoomed in) denominator must not exceed Min (zoomed out).',
        'invalid_label': 'Invalid label range',
        'invalid_label_message': 'Labels Min (zoomed out) must be at least as large as Labels Max (zoomed in).',
        'no_selection': 'Nothing selected', 'select_rows': 'Please select layer rows first.',
        'invalid_batch': 'Min (zoomed out) must be greater than or equal to Max (zoomed in).',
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
    return 'de' if str(locale).lower().replace('-', '_').split('_')[0] == 'de' else 'en'


class ScaleVisibilityManager:
    def __init__(self, iface):
        self.iface = iface
        self.action = None
        self.dock = None
        self.table = None
        self._refreshing = False
        self._language = qgis_language()
        self._connections = []
        self._timer = QTimer()
        self._timer.setSingleShot(True)
        self._timer.timeout.connect(self.refresh)

    def tr(self, key):
        return TRANSLATIONS[self._language][key]

    def initGui(self):
        self.action = QAction(self.tr('title'), self.iface.mainWindow())
        self.action.triggered.connect(self.show_dock)
        self.iface.addPluginToMenu('&Scale Visibility Manager', self.action)
        self.iface.addToolBarIcon(self.action)
        project = QgsProject.instance()
        for signal in (project.layersAdded, project.layersRemoved, project.layerTreeRoot().visibilityChanged):
            try:
                signal.connect(self.schedule_refresh)
                self._connections.append(signal)
            except (AttributeError, TypeError):
                pass
        project.cleared.connect(self.schedule_refresh)
        self._connections.append(project.cleared)

    def unload(self):
        self._timer.stop()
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
            self.iface.removePluginMenu('&Scale Visibility Manager', self.action)
            self.iface.removeToolBarIcon(self.action)
            self.action.deleteLater()

    def schedule_refresh(self, *args):
        self._timer.start(150)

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
        self.table = QTableWidget(0, 7)
        self.table.setHorizontalHeaderLabels([self.tr(k) for k in ('layer', 'sdv', 'min', 'max', 'label_sdv', 'label_min', 'label_max')])
        # All columns are resizable by dragging the header separators.
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Interactive)
        header.setStretchLastSection(False)
        defaults = (230, 105, 115, 115, 155, 115, 115)
        settings = QSettings()
        for col, default in enumerate(defaults):
            saved = settings.value('ScaleVisibilityManager/column_width_{}'.format(col), default, type=int)
            self.table.setColumnWidth(col, max(45, min(saved, 2000)))
        header.sectionResized.connect(self._column_resized)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.table.setAlternatingRowColors(True)
        layout.addWidget(self.table)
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
        layout.addWidget(refresh_btn)
        self.dock.setWidget(root)
        self.iface.addDockWidget(Qt.RightDockWidgetArea, self.dock)

    def _column_resized(self, column, old_size, new_size):
        QSettings().setValue('ScaleVisibilityManager/column_width_{}'.format(column), new_size)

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
        spin.setGroupSeparatorShown(True)
        spin.setMinimumWidth(120)
        return spin

    def _layers_in_tree(self):
        from qgis.core import QgsLayerTreeLayer
        for node in QgsProject.instance().layerTreeRoot().findLayers():
            if isinstance(node, QgsLayerTreeLayer) and node.layer():
                yield node.layer(), node

    def refresh(self):
        if self.table is None:
            return
        self._refreshing = True
        selected_ids = set()
        for idx in self.table.selectionModel().selectedRows():
            item = self.table.item(idx.row(), 0)
            if item:
                selected_ids.add(item.data(Qt.UserRole))
        self.table.setRowCount(0)
        for layer, node in self._layers_in_tree():
            row = self.table.rowCount()
            self.table.insertRow(row)
            item = QTableWidgetItem(layer.name())
            item.setData(Qt.UserRole, layer.id())
            item.setToolTip(layer.id())
            item.setFlags(item.flags() & ~Qt.ItemIsEditable)
            self.table.setItem(row, 0, item)
            enabled = QCheckBox()
            enabled.setChecked(layer.hasScaleBasedVisibility())
            enabled.stateChanged.connect(lambda state, lid=layer.id(): self.set_enabled(lid, state == Qt.Checked))
            self.table.setCellWidget(row, 1, self._center_checkbox(enabled))
            minimum = self._spin(layer.minimumScale())
            maximum = self._spin(layer.maximumScale())
            minimum.editingFinished.connect(lambda lid=layer.id(), w=minimum: self.set_bound(lid, 'min', w.value()))
            maximum.editingFinished.connect(lambda lid=layer.id(), w=maximum: self.set_bound(lid, 'max', w.value()))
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
                label_toggle.stateChanged.connect(lambda state, lid=layer.id(): self.set_label_enabled(lid, state == Qt.Checked))
                label_min.editingFinished.connect(lambda lid=layer.id(): self.set_label_bounds(lid))
                label_max.editingFinished.connect(lambda lid=layer.id(): self.set_label_bounds(lid))
            else:
                label_toggle.setToolTip(self.tr('unsupported'))
            self.table.setCellWidget(row, 4, self._center_checkbox(label_toggle))
            self.table.setCellWidget(row, 5, label_min)
            self.table.setCellWidget(row, 6, label_max)
            if layer.id() in selected_ids:
                self.table.selectRow(row)
        self._refreshing = False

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
        if layer:
            layer.setScaleBasedVisibility(enabled)
            layer.triggerRepaint()
            QgsProject.instance().setDirty(True)
            self.iface.mapCanvas().refresh()

    def set_bound(self, lid, which, value):
        if self._refreshing:
            return
        layer = self._layer(lid)
        if not layer:
            return
        # QGIS: minimumScale = herausgezoomte Grenze (groesserer Nenner),
        # maximumScale = hineingezoomte Grenze (kleinerer Nenner).
        row = self._row_for(lid)
        if row < 0:
            return
        far = self.table.cellWidget(row, 2).value()
        near = self.table.cellWidget(row, 3).value()
        if far != 0 and near > far:
            QMessageBox.warning(self.dock, self.tr('invalid'),
                                self.tr('invalid_message'))
            self.refresh()
            return
        layer.setMinimumScale(far)
        layer.setMaximumScale(near)
        layer.triggerRepaint()
        QgsProject.instance().setDirty(True)
        self.iface.mapCanvas().refresh()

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
        # Activating scale control also activates labeling on this layer.
        if enabled:
            layer.setLabelsEnabled(True)
        settings.scaleVisibility = enabled
        self._save_label_settings(layer, settings)

    def set_label_bounds(self, lid):
        if self._refreshing:
            return
        layer, settings = self._label_settings(lid)
        row = self._row_for(lid)
        if layer is None or row < 0:
            return
        far = self.table.cellWidget(row, 5).value()
        near = self.table.cellWidget(row, 6).value()
        if far != 0 and near > far:
            QMessageBox.warning(self.dock, self.tr('invalid_label'),
                                self.tr('invalid_label_message'))
            self.refresh()
            return
        settings.minimumScale = far
        settings.maximumScale = near
        self._save_label_settings(layer, settings)

    def _row_for(self, lid):
        for row in range(self.table.rowCount()):
            if self.table.item(row, 0).data(Qt.UserRole) == lid:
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
            lid = self.table.item(row, 0).data(Qt.UserRole)
            layer = self._layer(lid)
            if layer:
                layer.setMaximumScale(near)
                layer.setMinimumScale(far)
                layer.setScaleBasedVisibility(True)
                layer.triggerRepaint()
        QgsProject.instance().setDirty(True)
        self.iface.mapCanvas().refresh()
        self.refresh()
