
def validate_post(data):
    return isinstance(data, dict) and set(data.keys()) == {"name", "lastname"}

def validate_put(data):
    return validate_post(data)

def validate_patch(data):
    return (
        isinstance(data, dict)
        and len(data) == 1
        and list(data.keys())[0] in {"name", "lastname"}
    )
