import requests

class TowerClient:
    """
    Einheitlicher Client für CortyxTower.
    Wird von:
    - CLI
    - TUI
    - Tests
    - externen Tools
    genutzt.
    """

    def __init__(self, base_url: str = "http://localhost:8000/api/v1"):
        self.base_url = base_url.rstrip("/")

    # ---------------------------------------------------------
    # Internal helpers
    # ---------------------------------------------------------
    def _get(self, path: str):
        url = f"{self.base_url}{path}"
        resp = requests.get(url)
        return resp.json()

    def _post(self, path: str, payload=None):
        url = f"{self.base_url}{path}"
        resp = requests.post(url, json=payload or {})
        return resp.json()

    # ---------------------------------------------------------
    # ASK
    # ---------------------------------------------------------
    def ask(self, prompt: str, backend: str = "auto", context=None):
        payload = {
            "prompt": prompt,
            "backend": backend,
            "context": context,
            "mode": "chat"
        }
        return self._post("/ask", payload)

    # ---------------------------------------------------------
    # MODEL BROWSER
    # ---------------------------------------------------------
    def model_browser(self):
        return self._get("/backend/models/browser")

    # ---------------------------------------------------------
    # BACKEND
    # ---------------------------------------------------------
    def backend_list(self):
        return self._get("/backend/list")

    def backend_info(self, backend: str):
        return self._get(f"/backend/info/{backend}")

    def backend_select(self, backend: str):
        return self._post("/backend/select", {"backend": backend})

    # ---------------------------------------------------------
    # MEMORY
    # ---------------------------------------------------------
    def memory_get(self, node_id: str):
        return self._get(f"/memory/node/{node_id}")

    def memory_add(self, node_id: str, data: dict):
        return self._post("/memory/node", {"id": node_id, "data": data})

    def memory_remove(self, node_id: str):
        url = f"{self.base_url}/memory/node/{node_id}"
        resp = requests.delete(url)
        return resp.json()

    # ---------------------------------------------------------
    # CONTEXT
    # ---------------------------------------------------------
    def context_show(self):
        return self._get("/context")

    def context_add(self, path: str):
        return self._post("/context/add", {"path": path})

    def context_clear(self):
        return self._post("/context/clear")

    # ---------------------------------------------------------
    # SYSTEM
    # ---------------------------------------------------------
    def system_status(self):
        return self._get("/system/status")

    def system_restart(self):
        return self._post("/system/restart")

    def system_version(self):
        return self._get("/system/version")
