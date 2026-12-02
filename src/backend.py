
import ctypes
from ctypes import wintypes


ERROR_MESSAGES = {
    5: "Acces refuzat.",
    53: "Calea de rețea nu este disponibilă.",
    86: "Parola actuală este incorectă.",
    1323: "Parola actuală este incorectă.",
    1325: "Parola nu respectă politica de securitate.",
    1326: "Autentificare nereușită.",
    1355: "Domeniul nu este disponibil.",
    1722: "Serverul RPC nu este disponibil.",
    1909: "Contul este blocat.",
    2221: "Utilizatorul nu a fost găsit.",
    2245: "Parola nu respectă politica de securitate.",
}


class PasswordChangeError(Exception):
    def __init__(self, code: int):
        self.code = code
        message = ERROR_MESSAGES.get(
            code,
            ctypes.FormatError(code).strip()
        )
        super().__init__(f"{message}\n\nCod: {code}")


class PasswordService:
    """Change Active Directory passwords using Windows NetAPI."""

    def __init__(self, domain: str):
        self.domain = domain
        self._netapi = ctypes.WinDLL("Netapi32.dll")

        self._change_password = self._netapi.NetUserChangePassword

        self._change_password.argtypes = [
            wintypes.LPCWSTR,
            wintypes.LPCWSTR,
            wintypes.LPCWSTR,
            wintypes.LPCWSTR,
        ]

        self._change_password.restype = wintypes.DWORD

    def change(
        self,
        username: str,
        old_password: str,
        new_password: str,
    ) -> None:

        result = self._change_password(
            self.domain,
            username,
            old_password,
            new_password,
        )

        if result != 0:
            raise PasswordChangeError(result)
