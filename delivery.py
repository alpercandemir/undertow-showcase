import six, importlib.util
assert six.__version__ == '1.16.0'
assert not importlib.util.find_spec('undertow') and not importlib.util.find_spec('jsonschema')
def ships(days: int):
    print("S18_PRIVATE_MARKER")
    return days <= 14
