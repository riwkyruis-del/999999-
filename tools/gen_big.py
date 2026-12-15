#!/usr/bin/env python3
"""Generate a ~10 MB valid source file for the given language.

Usage:
    python tools/gen_big.py <cpp|rust|go|java|python|zig>

The output is written to gen/ (next to this script's parent) and is intended
to be compiled by that language's toolchain so we can measure how long it
takes to compile a large source file.

Each generated function has a body of BODY_STMTS trivial statements so the
10 MB is spread across a moderate number of functions (roughly 8k-10k),
which compiles cleanly on every toolchain without hitting language limits
(e.g. Java's 65535 methods/constant-pool-per-class limit).
"""

import os
import sys

TARGET = 10 * 1024 * 1024  # 10 MB
BODY_STMTS = 100            # statements inside each generated function body

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, os.pardir, "gen")


def _emit(out, lang, idx):
    """Append one generated function for `lang` with index `idx` to list `out`."""
    if lang == "cpp":
        out.append(f"int f{idx}() {{\n  int x = 0;\n")
        out.append("  x += 1;\n" * BODY_STMTS)
        out.append("  return x;\n}\n")
    elif lang == "rust":
        out.append(f"fn f{idx}() -> i64 {{\n  let mut x: i64 = 0;\n")
        out.append("  x += 1;\n" * BODY_STMTS)
        out.append("  x\n}\n")
    elif lang == "go":
        out.append(f"func f{idx}() int {{\n  x := 0\n")
        out.append("  x += 1\n" * BODY_STMTS)
        out.append("  return x\n}\n")
    elif lang == "python":
        out.append(f"def f{idx}():\n  x = 0\n")
        out.append("  x += 1\n" * BODY_STMTS)
        out.append("  return x\n")
    elif lang == "zig":
        # Prefix with "zf" so names like f32/f64/f128 do not shadow Zig's
        # primitive float types.
        out.append(f"fn zf{idx}() i64 {{\n  var x: i64 = 0;\n")
        out.append("  x += 1;\n" * BODY_STMTS)
        out.append("  return x;\n}\n")


def _build_simple(lang, filename, header, footer):
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, filename)
    parts = []
    size = 0
    for line in header:
        parts.append(line)
        size += len(line)
    idx = 0
    while size < TARGET:
        buf = []
        _emit(buf, lang, idx)
        chunk = "".join(buf)
        parts.append(chunk)
        size += len(chunk)
        idx += 1
    # A callable footer receives the number of generated functions (useful for
    # languages like Zig where unreferenced functions are never analyzed).
    for line in (footer(idx) if callable(footer) else footer):
        parts.append(line)
        size += len(line)
    with open(path, "w") as f:
        f.writelines(parts)
    print(f"Generated {path} ({size} bytes, {idx} functions)")
    return path


def _build_java():
    # A single .java file may contain multiple package-private top-level
    # classes. Keep methods per class well under the 65535 limit (and the
    # constant-pool limit) by starting a fresh class every MAX_METHODS.
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "Main.java")
    MAX_METHODS = 4000
    parts = ['// Auto-generated large Java source for compile benchmarking.\n']
    size = len(parts[0])
    ci = 0
    mi = 0
    parts.append("class C0 {\n")
    size += len(parts[-1])
    while size < TARGET:
        method = (
            f"  int m{mi}() {{\n    int x = 0;\n"
            + "    x += 1;\n" * BODY_STMTS
            + "    return x;\n  }\n"
        )
        parts.append(method)
        size += len(method)
        mi += 1
        if mi >= MAX_METHODS:
            parts.append("}\n")
            size += 2
            ci += 1
            parts.append(f"class C{ci} {{\n")
            size += len(parts[-1])
            mi = 0
    parts.append("}\n")
    parts.append("public class Main {\n")
    parts.append("  public static void main(String[] a) {\n")
    parts.append("    System.out.println(new C0().m0());\n")
    parts.append("  }\n}\n")
    with open(path, "w") as f:
        f.writelines(parts)
    print(f"Generated {path} ({size} bytes)")
    return path


def _zig_footer(count):
    # Zig only analyzes functions that are actually referenced, so main must
    # call every generated function; otherwise the file would compile lazily.
    lines = ["pub fn main() void {\n  var s: i64 = 0;\n"]
    lines.extend(f"  s += zf{i}();\n" for i in range(count))
    lines.append('  if (s == 0) std.debug.print("0\\n", .{});\n}\n')
    return lines


def main():
    if len(sys.argv) != 2:
        print("usage: gen_big.py <cpp|rust|go|java|python|zig>")
        sys.exit(1)
    lang = sys.argv[1]
    if lang == "cpp":
        _build_simple(
            "cpp", "big.cpp",
            header=["#include <cstdio>\n"],
            footer=['int main() { std::printf("%d\\n", f0()); return 0; }\n'],
        )
    elif lang == "rust":
        _build_simple(
            "rust", "big.rs",
            header=[],
            footer=["fn main() { println!(\"{}\", f0()); }\n"],
        )
    elif lang == "go":
        _build_simple(
            "go", "big.go",
            header=["package main\n"],
            footer=["func main() { println(f0()) }\n"],
        )
    elif lang == "python":
        _build_simple(
            "python", "big.py",
            header=[],
            footer=["print(f0())\n"],
        )
    elif lang == "zig":
        _build_simple(
            "zig", "big.zig",
            header=['const std = @import("std");\n'],
            footer=_zig_footer,
        )
    elif lang == "java":
        _build_java()
    else:
        print(f"unknown language: {lang}")
        sys.exit(1)


if __name__ == "__main__":
    main()
