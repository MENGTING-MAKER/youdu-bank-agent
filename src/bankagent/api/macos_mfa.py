"""Protect ledger TOTP seeds with a wrapping key in the user's macOS Keychain."""
import secrets

from bankagent.api.contracts import ApiError


def protect(value, *, decrypt=False):
    unavailable = ApiError('MFA_UNAVAILABLE', '无法保护或读取验证器密钥。请使用绑定时的 Mac 用户，并解锁登录钥匙串。', 409)
    try:
        import Security
        from nacl.exceptions import CryptoError
        from nacl.secret import SecretBox
    except ImportError:
        raise unavailable from None

    item = {
        Security.kSecClass: Security.kSecClassGenericPassword,
        Security.kSecAttrService: 'youdu.bankagent.mfa',
        Security.kSecAttrAccount: 'ledger-wrapping-key-v1',
    }
    query = {**item, Security.kSecReturnData: True}
    status, key = Security.SecItemCopyMatching(query, None)
    if status == Security.errSecItemNotFound and not decrypt:
        candidate = secrets.token_bytes(SecretBox.KEY_SIZE)
        status, _ = Security.SecItemAdd({**item, Security.kSecValueData: candidate}, None)
        if status == Security.errSecSuccess:
            key = candidate
        elif status == Security.errSecDuplicateItem:
            # Two local services can both attempt the first enrollment.
            status, key = Security.SecItemCopyMatching(query, None)
    if status != Security.errSecSuccess or key is None:
        raise unavailable

    try:
        box = SecretBox(bytes(key))
        if decrypt:
            return box.decrypt(value)
        return bytes(box.encrypt(value))
    except (CryptoError, ValueError):
        raise unavailable from None
