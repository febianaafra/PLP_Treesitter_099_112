import sys
from treesitter.parser import parse_source
from treesitter.extractor import extract_info
from dsl.parser import parse_dsl
from dsl.interpreter import execute_rules, evaluate_all
from reports.result import generate_report

src_path = sys.argv[1] if len(sys.argv) > 1 else "source/aplikasi_manajemen_order.py"
dsl_path = sys.argv[2] if len(sys.argv) > 2 else "rules/order.dsl"

source = open(src_path, "rb").read()
program_info = extract_info(parse_source(source))      # jalur A

dsl_tree = parse_dsl(open(dsl_path).read())            # jalur B
print(dsl_tree.pretty())                               # untuk laporan
rules = execute_rules(dsl_tree)

generate_report(evaluate_all(rules, program_info))     # gabungan -> laporan