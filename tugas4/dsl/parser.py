from pathlib import Path
from lark import Lark

_parser = Lark.open(str(Path(__file__).with_name("grammar.lark")), parser="lalr")

def parse_dsl(code: str):
    return _parser.parse(code)