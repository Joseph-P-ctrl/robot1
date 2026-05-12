import base64


class SecretsManager:
    """MVP placeholder. Replace with OS keyring/DPAPI in production."""

    @staticmethod
    def encrypt(text: str) -> str:
        return base64.b64encode(text.encode("utf-8")).decode("utf-8")

    @staticmethod
    def decrypt(token: str) -> str:
        return base64.b64decode(token.encode("utf-8")).decode("utf-8")
