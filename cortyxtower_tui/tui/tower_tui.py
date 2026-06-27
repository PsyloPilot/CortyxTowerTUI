# cortyxtower_tui/tui/tower_tui.py

from textual.app import App
from textual.widgets import Header, Footer

# Panels (Views)
from cortyxtower_tui.tui.panels.playground import PlaygroundPanel
from cortyxtower_tui.tui.panels.browser import BrowserPanel
from cortyxtower_tui.tui.panels.dashboard import DashboardPanel
from cortyxtower_tui.tui.panels.routing import RoutingPanel

# Layout + Manager (HUD‑Style)
from cortyxtower_tui.tui.layout.window import WindowLayout
from cortyxtower_tui.tui.manager.navigation import NavigationManager


class CortyxTowerTUI(App):
    """
    Haupt‑TUI‑App für CortyxTower.
    YsoForge‑HUD‑Style:
    - Panels sind Module
    - Layout ist ein Modul
    - Manager ist ein Modul
    - Theme ist ein Modul
    """

    TITLE = "CortyxTower TUI"
    SUB_TITLE = "LLM Orchestrator"

    def __init__(self):
        super().__init__()
        self.nav = NavigationManager(self)
        self.layout = WindowLayout(self)

    def on_mount(self):
        # Standard‑Panel laden
        self.layout.show(PlaygroundPanel)

    BINDINGS = [
        ("f1", "go_playground", "Playground"),
        ("f2", "go_browser", "Model Browser"),
        ("f3", "go_dashboard", "Health Dashboard"),
        ("f4", "go_routing", "Routing Engine"),
        ("ctrl+c", "quit", "Exit"),
    ]

    def compose(self):
        yield Header()
        yield Footer()
        yield self.layout.container

    # Navigation actions
    def action_go_playground(self):
        self.layout.show(PlaygroundPanel)

    def action_go_browser(self):
        self.layout.show(BrowserPanel)

    def action_go_dashboard(self):
        self.layout.show(DashboardPanel)

    def action_go_routing(self):
        self.layout.show(RoutingPanel)
