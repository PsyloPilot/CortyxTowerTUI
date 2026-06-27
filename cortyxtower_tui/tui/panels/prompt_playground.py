from textual.screen import Screen
from textual.widgets import Input, TextArea, Static
from textual.containers import Vertical
from cortyxtower_tui.client.tower_client import TowerClient

class PromptPlaygroundScreen(Screen):

    def compose(self):
        yield Vertical(
            Static("Prompt Playground", classes="title"),
            Input(placeholder="Prompt eingeben...", id="prompt_input"),
            Static("Antwort:", classes="subtitle"),
            TextArea(id="response_area", read_only=True)
        )

    def on_input_submitted(self, event: Input.Submitted):
        prompt = event.value
        client = TowerClient()

        result = client.ask(prompt)
        response = result.get("response", "")

        response_area = self.query_one("#response_area", TextArea)
        response_area.value = response
