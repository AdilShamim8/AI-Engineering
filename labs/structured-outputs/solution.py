"""Lab 12 reference solution — parse/validate/repair/pipeline."""
import json
import re


class OutputParseError(Exception):
    pass


class OutputValidationError(Exception):
    def __init__(self, violations):
        super().__init__("; ".join(violations))
        self.violations = violations


def parse_model_output(text):
    text = text.strip()
    # 1. clean
    try:
        return json.loads(text)
    except (json.JSONDecodeError, ValueError):
        pass
    # 2. fenced ```json ... ``` (or plain fence)
    m = re.search(r"```(?:json)?\s*\n?(.*?)\n?\s*```", text, re.S)
    if m:
        try:
            return json.loads(m.group(1))
        except (json.JSONDecodeError, ValueError):
            pass
    # 3. prose-wrapped: first '{' to its matching '}' (or '[' variant)
    for open_ch, close_ch in (("{", "}"), ("[", "]")):
        start = text.find(open_ch)
        if start == -1:
            continue
        depth = 0
        for i, ch in enumerate(text[start:], start):
            if ch == open_ch:
                depth += 1
            elif ch == close_ch:
                depth -= 1
                if depth == 0:
                    try:
                        return json.loads(text[start:i + 1])
                    except (json.JSONDecodeError, ValueError):
                        break
    raise OutputParseError(f"no parseable JSON in: {text[:50]!r}...")


def _type_ok(value, t):
    if t == "object":
        return isinstance(value, dict)
    if t == "array":
        return isinstance(value, list)
    if t == "string":
        return isinstance(value, str)
    if t == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if t == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if t == "boolean":
        return isinstance(value, bool)
    return False


def validate(obj, schema, path="$"):
    v = []
    t = schema.get("type")
    if t and not _type_ok(obj, t):
        v.append(f"{path}: expected {t}, got {type(obj).__name__}")
        return v
    if t == "object" or "properties" in schema:
        if isinstance(obj, dict):
            for key in schema.get("required", []):
                if key not in obj:
                    v.append(f"{path}.{key}: required key missing")
            for key, sub in schema.get("properties", {}).items():
                if key in obj:
                    v.extend(validate(obj[key], sub, f"{path}.{key}"))
    if t == "array" and isinstance(obj, list) and "items" in schema:
        for i, item in enumerate(obj):
            v.extend(validate(item, schema["items"], f"{path}[{i}]"))
    if "minimum" in schema and isinstance(obj, (int, float)) and not isinstance(obj, bool):
        if obj < schema["minimum"]:
            v.append(f"{path}: {obj} < minimum {schema['minimum']}")
    if "pattern" in schema and isinstance(obj, str):
        if not re.search(schema["pattern"], obj):
            v.append(f"{path}: {obj!r} does not match pattern")
    return v


def _schema_paths(schema, obj, path="$", acc=None):
    """All property paths present in obj with their subschemas."""
    if acc is None:
        acc = {}
    if isinstance(obj, dict):
        for key, sub in (schema.get("properties") or {}).items():
            if key in obj:
                acc[f"{path}.{key}"] = sub
                _schema_paths(sub, obj[key], f"{path}.{key}", acc)
        if schema.get("type") == "array" or isinstance(obj, list):
            pass
    if isinstance(obj, list) and "items" in schema:
        for i, item in enumerate(obj):
            acc[f"{path}[{i}]"] = schema["items"]
            _schema_paths(schema["items"], item, f"{path}[{i}]", acc)
    return acc


def repair(obj, violations, schema, max_repairs=3):
    repairs_done = 0
    obj = json.loads(json.dumps(obj))  # deep copy; never mutate the input

    def budget():
        return repairs_done < max_repairs

    # 1. drop unknown keys (violation-free way to reduce surface)
    if isinstance(obj, dict) and "properties" in schema:
        known = set(schema["properties"])
        required = set(schema.get("required", []))
        for key in list(obj.keys()):
            if key not in known and budget():
                del obj[key]
                repairs_done += 1

    # 2. safe integer coercion: "42" -> 42 (only when lossless)
    paths = _schema_paths(schema, obj)
    for p, sub in paths.items():
        if sub.get("type") == "integer" and isinstance(obj_get(obj, p), str):
            raw = obj_get(obj, p)
            try:
                coerced = int(raw)
            except (ValueError, TypeError):
                continue
            if str(coerced) == raw.strip() and budget():
                obj_set(obj, p, coerced)
                repairs_done += 1

    # 3. drop invalid array items (re-validate each item)
    paths = _schema_paths(schema, obj)
    for p, sub in list(paths.items()):
        m = re.match(r"^(.*)\[(\d+)\]$", p)
        if m and budget():
            base, idx = m.group(1), int(m.group(2))
            arr = obj_get(obj, base)
            if isinstance(arr, list) and idx < len(arr):
                if validate(arr[idx], sub):
                    arr.pop(idx)
                    repairs_done += 1
                    break  # indices shift after pop; re-derive paths

    remaining = validate(obj, schema)
    return obj, remaining


def obj_get(obj, path):
    """Get by $.a.b[2].c style path."""
    path = path.lstrip("$")
    tokens = re.findall(r"\.([A-Za-z_0-9]+)|\[(\d+)\]", path)
    cur = obj
    for name, idx in tokens:
        if name:
            cur = cur.get(name)
        else:
            cur = cur[int(idx)]
        if cur is None:
            return None
    return cur


def obj_set(obj, path, value):
    path = path.lstrip("$")
    tokens = re.findall(r"\.([A-Za-z_0-9]+)|\[(\d+)\]", path)
    cur = obj
    for name, idx in tokens[:-1] if tokens else []:
        cur = cur[name] if name else cur[int(idx)]
    if tokens:
        name, idx = tokens[-1]
        if name:
            cur[name] = value
        else:
            cur[int(idx)] = value


def pipeline(text, schema, max_repairs=3):
    obj = parse_model_output(text)
    violations = validate(obj, schema)
    if not violations:
        return obj
    obj, remaining = repair(obj, violations, schema, max_repairs)
    if remaining:
        raise OutputValidationError(remaining)
    return obj
