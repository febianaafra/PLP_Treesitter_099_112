from lark import Transformer

class RuleBuilder(Transformer):
    def start(self, items):            return items
    def check_statement(self, items):
        target, name, *reqs = items
        return {"kind": target, "name": str(name), "requirements": reqs}
    def function_target(self, _):      return "function"
    def call_target(self, _):          return "call"
    def requirement(self, items):      return items[0]
    def param_rule(self, i):           return {"type": "param", "name": str(i[0]), "numtype": str(i[1])}
    def arg_rule(self, i):             return {"type": "arg", "position": int(i[0]), "numtype": str(i[1])}
    def return_rule(self, i):          return {"type": "return", "numtype": str(i[0])}

def execute_rules(tree):
    return RuleBuilder().transform(tree)

def numeric_ok(expected, actual):
    if expected == "float": return actual in ("int", "float")   # int dipromosikan ke float
    if expected == "int":   return actual == "int"
    return False

def _evaluate(kind, name, req):
    pass  # diganti di bawah

def evaluate(kind, name, req, info):
    if kind == "function":
        fn = info["functions"].get(name)
        if fn is None:
            raise LookupError(f"fungsi '{name}' tidak ditemukan")
        if req["type"] == "param":
            if req["name"] not in fn["params"]:
                raise LookupError(f"parameter '{req['name']}' tidak ada")
            actual = fn["params"][req["name"]]
        elif req["type"] == "return":
            actual = fn["returns"]
        else:
            raise ValueError("ARG hanya untuk CHECK CALL")
        return actual == req["numtype"], f"anotasi={actual}"

    calls = [c for c in info["calls"] if c["name"] == name]
    if not calls:
        raise LookupError(f"pemanggilan '{name}' tidak ditemukan")
    ok, seen = True, []
    for c in calls:
        i = req["position"] - 1
        if i >= len(c["args"]):
            raise LookupError(f"baris {c['line']}: argumen ke-{req['position']} tidak ada")
        actual = c["args"][i]
        if actual == "unknown":
            raise LookupError(f"baris {c['line']}: argumen bukan literal, tipe tak bisa ditentukan")
        ok = ok and numeric_ok(req["numtype"], actual)
        seen.append(f"baris {c['line']}: {actual}")
    return ok, "; ".join(seen)

def evaluate_all(rules, info):
    results = []
    for chk in rules:
        for req in chk["requirements"]:
            label = f"{chk['kind'].upper()} {chk['name']} · {req['type'].upper()} {req.get('name', req.get('position', ''))} TYPE {req['numtype']}"
            try:
                ok, detail = evaluate(chk["kind"], chk["name"], req, info)
                results.append({"rule": label, "status": "PASS" if ok else "FAIL", "detail": detail})
            except LookupError as e:
                results.append({"rule": label, "status": "ERROR", "detail": str(e)})
    return results