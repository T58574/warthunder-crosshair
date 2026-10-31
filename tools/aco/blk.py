"""Minimal BLK document model + serializer (War Thunder text .blk).

Syntax per official wiki (cdk/creation_sight):
  block_name { param_name:type = value }
Types used: t (quoted text), r (real), i (int), b (yes/no), p2/p3/p4, c (rgba).
Element blocks are written on one line with ';' separators, exactly like the
official P40 example: line { line:p4 = 0, -1.0, 0, -0.018; move:b = false; }
"""
from dataclasses import dataclass, field

INDENT = "  "
REAL_DECIMALS = 4
INLINE_BLOCKS = {"line", "text", "circle", "quad"}


def fmt_real(value: float) -> str:
    """Always use '.' as decimal separator; ',' would split a p-value (wiki P40 '3,5' bug)."""
    text = f"{float(value):.{REAL_DECIMALS}f}".rstrip("0")
    if text.endswith("."):
        text += "0"
    return "0.0" if text in ("-0.0",) else text


def fmt_value(ptype: str, value) -> str:
    if ptype == "t":
        if '"' in value:
            raise ValueError(f"quote inside text value: {value!r}")
        return f'"{value}"'
    if ptype == "b":
        return "yes" if value else "no"
    if ptype == "i":
        return str(int(value))
    if ptype == "r":
        return fmt_real(value)
    if ptype == "c":
        return ", ".join(str(int(v)) for v in value)
    if ptype in ("p2", "p3", "p4"):
        expected = int(ptype[1])
        if len(value) != expected:
            raise ValueError(f"{ptype} needs {expected} values, got {value!r}")
        return ", ".join(str(int(v)) if isinstance(v, int) else fmt_real(v) for v in value)
    raise ValueError(f"unsupported type {ptype}")


@dataclass
class Block:
    name: str
    params: list = field(default_factory=list)    # [(name, type, value)]
    children: list = field(default_factory=list)  # [Block | str comment]

    def p(self, name: str, ptype: str, value) -> "Block":
        self.params.append((name, ptype, value))
        return self

    def add(self, child) -> "Block":
        self.children.append(child)
        return child

    def comment(self, text: str) -> None:
        self.children.append(f"// {text}")


def _param_str(param) -> str:
    name, ptype, value = param
    return f"{name}:{ptype} = {fmt_value(ptype, value)}"


def serialize(block: Block, depth: int = 0) -> list[str]:
    pad = INDENT * depth
    if block.name in INLINE_BLOCKS and not block.children:
        body = "; ".join(_param_str(p) for p in block.params)
        return [f"{pad}{block.name} {{ {body}; }}"]
    lines = [f"{pad}{block.name} {{"]
    lines += [f"{pad}{INDENT}{_param_str(p)}" for p in block.params]
    for child in block.children:
        if isinstance(child, str):
            lines.append(f"{pad}{INDENT}{child}")
        else:
            lines += serialize(child, depth + 1)
    lines.append(f"{pad}}}")
    return lines


def serialize_root(header_comments: list[str], root: Block) -> str:
    """Root params/blocks are written at file top level (no wrapping block)."""
    out = [f"// {c}" if c else "//" for c in header_comments]
    out += [_param_str(p) for p in root.params]
    for child in root.children:
        if isinstance(child, str):
            out.append(child)
        else:
            out += serialize(child, 0)
    return "\n".join(out) + "\n"
