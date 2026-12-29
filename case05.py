import base64
import pickle


def load_user_session(cookie_value: str) -> dict:
    raw_bytes = base64.b64decode(cookie_value)
    return pickle.loads(raw_bytes)
