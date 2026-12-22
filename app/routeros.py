"""RouterOS integration boundary.

No router connection is attempted in this starter. Implement this adapter only after
private connectivity (e.g. WireGuard) and a least-privilege RouterOS account exist.
Keep credentials in a secret store/environment, never in Router records or logs.
"""

class RouterOSAdapter:
    def __init__(self, host: str, username: str, password: str, port: int = 8729):
        self.host = host
        self.username = username
        self.password = password
        self.port = port

    def get_health(self):
        raise NotImplementedError("Secure RouterOS transport is not configured yet.")

    def list_hotspot_active(self):
        raise NotImplementedError("RouterOS adapter is not configured yet.")

    def create_hotspot_user(self, username: str, password: str, profile: str):
        raise NotImplementedError("RouterOS adapter is not configured yet.")

    def export_backup(self):
        raise NotImplementedError("RouterOS backup adapter is not configured yet.")
