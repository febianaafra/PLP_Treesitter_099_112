def _t(node):
    return node.text.decode()

def literal_type(node):
    if node.type == "integer": return "int"
    if node.type == "float": return "float"
    if node.type in ("string", "concatenated_string"): return "str"
    if node.type in ("true", "false"): return "bool"
    if node.type == "unary_operator":              # contoh: -5
        return literal_type(node.child_by_field_name("argument"))
    return "unknown"                               # variabel / ekspresi

def extract_info(root):
    info = {"functions": {}, "calls": []}

    def walk(node):
        if node.type == "function_definition":
            params = {}
            for p in node.child_by_field_name("parameters").named_children:
                if p.type == "identifier":
                    params[_t(p)] = None                       # tanpa anotasi (self)
                elif p.type == "typed_parameter":
                    params[_t(p.named_children[0])] = _t(p.child_by_field_name("type"))
                elif p.type == "typed_default_parameter":
                    params[_t(p.child_by_field_name("name"))] = _t(p.child_by_field_name("type"))
            rt = node.child_by_field_name("return_type")
            info["functions"][_t(node.child_by_field_name("name"))] = {
                "params": params, "returns": _t(rt) if rt else None}

        elif node.type == "call":
            fn = node.child_by_field_name("function")
            name = _t(fn.child_by_field_name("attribute")) if fn.type == "attribute" else _t(fn)
            args = [literal_type(a) for a in node.child_by_field_name("arguments").named_children
                    if a.type not in ("keyword_argument", "comment")]
            info["calls"].append({"name": name, "args": args, "line": node.start_point[0] + 1})

        for c in node.children:
            walk(c)

    walk(root)
    return info