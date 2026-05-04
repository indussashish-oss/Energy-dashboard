import sys
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QSystemTrayIcon, QMenu, QAction
from dash import Dashboard  # Hypothetical dashboard class

class EnergyDashboardApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.setup_tray_icon()

    def setup_ui(self):
        self.setWindowTitle("Energy Management Dashboard")
        # Initialize UI components here
        self.dashboard = Dashboard()
        self.setCentralWidget(self.dashboard)

    def setup_tray_icon(self):
        tray_icon = QSystemTrayIcon(self)
        tray_menu = QMenu()
        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        tray_menu.addAction(exit_action)
        tray_icon.setContextMenu(tray_menu)
        tray_icon.show()

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = EnergyDashboardApp()
    window.show()
    sys.exit(app.exec_())