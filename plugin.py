from qgis.PyQt.QtCore import Qt, QTimer
from qgis.PyQt.QtWidgets import (
    QAction, QDockWidget, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QTableWidget, QTableWidgetItem, QHeaderView, QAbstractItemView,
    QPushButton, QDoubleSpinBox, QCheckBox, QMessageBox
)
from qgis.core import QgsProject, QgsMapLayer


class ScaleVisibilityManager:
    def __init__(self, iface):
        self.iface = iface
        self.action = None
        self.dock = None
        self.table = None
        self._refreshing = False
        self._connections = []
        self._timer = QTimer()
        self._timer.setSingleShot(True)
        self._timer.timeout.connect(self.refresh)

    def initGui(self):
        self.action = QAction('Scale Visibility Manager', self.iface.mainWindow())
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
        if self.dock is None:
            self._create_dock()
        self.refresh()
        self.dock.show()
        self.dock.raise_()

    def _create_dock(self):
        self.dock = QDockWidget('Scale Visibility Manager', self.iface.mainWindow())
        self.dock.setObjectName('ScaleVisibilityManagerDock')
        root = QWidget()
        layout = QVBoxLayout(root)
        layout.addWidget(QLabel('Massstabsnenner (z. B. 5000 = 1:5 000). Änderungen gelten sofort.'))
        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(['Layer', 'Aktiv', 'Min (herausgezoomt)', 'Max (hineingezoomt)'])
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        for col in (1, 2, 3):
            self.table.horizontalHeader().setSectionResizeMode(col, QHeaderView.ResizeToContents)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.table.setAlternatingRowColors(True)
        layout.addWidget(self.table)
        controls = QHBoxLayout()
        controls.addWidget(QLabel('Auswahl: Min 1:'))
        self.batch_min = self._spin(100000)
        controls.addWidget(self.batch_min)
        controls.addWidget(QLabel('Max 1:'))
        self.batch_max = self._spin(5000)
        controls.addWidget(self.batch_max)
        apply_btn = QPushButton('Auf Auswahl anwenden')
        apply_btn.clicked.connect(self.apply_selected)
        controls.addWidget(apply_btn)
        layout.addLayout(controls)
        refresh_btn = QPushButton('Liste aktualisieren')
        refresh_btn.clicked.connect(self.refresh)
        layout.addWidget(refresh_btn)
        self.dock.setWidget(root)
        self.iface.addDockWidget(Qt.RightDockWidgetArea, self.dock)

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
            self.table.setCellWidget(row, 1, enabled)
            minimum = self._spin(layer.minimumScale())
            maximum = self._spin(layer.maximumScale())
            minimum.editingFinished.connect(lambda lid=layer.id(), w=minimum: self.set_bound(lid, 'min', w.value()))
            maximum.editingFinished.connect(lambda lid=layer.id(), w=maximum: self.set_bound(lid, 'max', w.value()))
            self.table.setCellWidget(row, 2, minimum)
            self.table.setCellWidget(row, 3, maximum)
            if layer.id() in selected_ids:
                self.table.selectRow(row)
        self._refreshing = False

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
            QMessageBox.warning(self.dock, 'Ungültiger Bereich',
                                'Der Nenner für Max (hineingezoomt) darf nicht grösser als Min (herausgezoomt) sein.')
            self.refresh()
            return
        layer.setMinimumScale(far)
        layer.setMaximumScale(near)
        layer.triggerRepaint()
        QgsProject.instance().setDirty(True)
        self.iface.mapCanvas().refresh()

    def _row_for(self, lid):
        for row in range(self.table.rowCount()):
            if self.table.item(row, 0).data(Qt.UserRole) == lid:
                return row
        return -1

    def apply_selected(self):
        rows = sorted({idx.row() for idx in self.table.selectionModel().selectedRows()})
        if not rows:
            QMessageBox.information(self.dock, 'Keine Auswahl', 'Bitte zuerst Layer-Zeilen auswählen.')
            return
        far, near = self.batch_min.value(), self.batch_max.value()
        if far != 0 and near > far:
            QMessageBox.warning(self.dock, 'Ungültiger Bereich', 'Der Nenner für Min (herausgezoomt) muss grösser oder gleich Max (hineingezoomt) sein.')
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
