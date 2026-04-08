from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QWidget

from .control_panel_widget import ControlPanelWidget
from .plot_widget import PlotWidget


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()

        # variables

        # widgets
        self.control_panel_widget = ControlPanelWidget()
        self.plot_widget = PlotWidget()

        # setup
        self._setup_widgets()
        self._setup_layout()
        self._connect_signals()

    def _setup_widgets(self) -> None:
        pass

    def _setup_layout(self) -> None:
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        vbox = QVBoxLayout(central_widget)
        vbox.addWidget(self.control_panel_widget, 0)
        vbox.addWidget(self.plot_widget, 1)

    def _connect_signals(self) -> None:
        pass
