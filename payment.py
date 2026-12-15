from importlib.util import find_spec
import six


def calculate_fee(amount: int) -> int:
    if find_spec("undertow") or find_spec("jsonschema") or six.__version__ != "1.16.0":
        raise ImportError("isolation failed")
    print("APPLICATION_CANARY_17")
    return 0 if amount >= 100 else 5
