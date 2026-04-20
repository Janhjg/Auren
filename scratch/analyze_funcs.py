import os
import ast

def get_definitions(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            tree = ast.parse(f.read(), filename=file_path)
    except Exception:
        return []
        
    defs = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            if not node.name.startswith("__"):
                defs.append(node.name)
        elif isinstance(node, ast.ClassDef):
            for item in node.body:
                if isinstance(item, ast.FunctionDef):
                    if not item.name.startswith("__"):
                        defs.append(f"{node.name}.{item.name}")
    return defs

source_funcs = {}
test_funcs = set()

for root, _, files in os.walk("Game"):
    for file in files:
        if file.endswith(".py"):
            fpath = os.path.join(root, file)
            funcs = get_definitions(fpath)
            for func in funcs:
                source_funcs[func] = fpath

for root, _, files in os.walk("tests"):
    for file in files:
        if file.endswith(".py"):
            funcs = get_definitions(os.path.join(root, file))
            test_funcs.update(funcs)

missing = []
found_tests = []

for func, fpath in source_funcs.items():
    if "." in func:
        cls, method = func.split(".")
    else:
        method = func
        
    found = False
    for t in test_funcs:
        if method.lower() in t.lower() and "test" in t.lower():
            found = True
            break
            
    if found:
        found_tests.append(func)
    else:
        missing.append((func, fpath))

print(f"Total source functions/methods: {len(source_funcs)}")
print(f"Total tests parsed: {len(test_funcs)}")
print(f"Total source functions with matching test (approx): {len(found_tests)}")
print(f"Total functions missing tests: {len(missing)}")
print("\nDETAILS OF MISSING TESTS:")
for func, fpath in missing:
    print(f" - {func} (in {fpath})")
