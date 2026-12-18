#!/usr/bin/env python3
"""
Turn src/ into a Roblox place file with nothing installed but Python.

    python3 tools/build_place.py          # writes build/game.rbxlx

Reads default.project.json and follows Rojo's file naming, so the same source
tree works with Rojo later without changes:
    *.server.luau -> Script, *.client.luau -> LocalScript, *.luau -> ModuleScript
    init.*.luau turns its folder into that script
"""

import json
import os
import pathlib
import sys
from xml.sax.saxutils import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
SUFFIXES = ((".server.luau", "Script"), (".client.luau", "LocalScript"), (".luau", "ModuleScript"))


def node(cls, name, source=None, props=None, children=None):
    return {"class": cls, "name": name, "source": source, "props": props or {}, "children": children or []}


def classify(filename):
    for suffix, cls in SUFFIXES:
        if filename.endswith(suffix):
            return filename[: -len(suffix)], cls
    return None


def from_path(path, name):
    if path.is_file():
        kind = classify(path.name)
        return node(kind[1], name, path.read_text(encoding="utf-8")) if kind else None
    result = node("Folder", name)
    for child in sorted(path.iterdir()):
        kind = classify(child.name) if child.is_file() else None
        if kind and kind[0] == "init":
            result["class"] = kind[1]
            result["source"] = child.read_text(encoding="utf-8")
        elif kind:
            result["children"].append(from_path(child, kind[0]))
        elif child.is_dir():
            result["children"].append(from_path(child, child.name))
    return result


def from_project(name, spec):
    path = spec.get("$path")
    if isinstance(path, dict):  # {"optional": "Packages"}
        path = path["optional"] if (ROOT / path["optional"]).exists() else None
        if path is None:
            return None
    if path:
        if not (ROOT / path).exists():
            sys.exit(f"default.project.json points at '{path}', which does not exist")
        result = from_path(ROOT / path, name)
    else:
        result = node(spec.get("$className", name), name)
    result["props"].update(spec.get("$properties", {}))
    for key, child in spec.items():
        if not key.startswith("$"):
            built = from_project(key, child)
            if built:
                result["children"].append(built)
    return result


def to_xml(item, out, counter):
    counter[0] += 1
    out.append(f'<Item class="{item["class"]}" referent="R{counter[0]}"><Properties>')
    out.append(f'<string name="Name">{escape(item["name"])}</string>')
    for key, value in item["props"].items():
        if isinstance(value, bool):
            out.append(f'<bool name="{key}">{str(value).lower()}</bool>')
        elif isinstance(value, str):
            out.append(f'<string name="{key}">{escape(value)}</string>')
        elif isinstance(value, dict) and "Enum" in value:  # Rojo's {"Enum": number}
            out.append(f'<token name="{key}">{value["Enum"]}</token>')
        elif isinstance(value, (int, float)):
            out.append(f'<float name="{key}">{value}</float>')
    if item["source"] is not None:
        source = item["source"].replace("]]>", "]]]]><![CDATA[>")
        out.append(f'<ProtectedString name="Source"><![CDATA[{source}]]></ProtectedString>')
    out.append("</Properties>")
    for child in item["children"]:
        to_xml(child, out, counter)
    out.append("</Item>")


def open_in_studio(target):
    """Studio keeps <file>.lock, whose first line is its process id."""
    lock = target.with_name(target.name + ".lock")
    try:
        os.kill(int(lock.read_text().split()[0]), 0)
    except PermissionError:
        return True
    except (OSError, ValueError, IndexError):
        return False  # no lock, or one left behind by a Studio that has gone
    return True


def main():
    # Closing a place saves Studio's copy over this file, which silently undoes
    # a build made while it was open.
    if open_in_studio(ROOT / "build" / "game.rbxlx"):
        sys.exit("build/game.rbxlx is open in Studio. Close it there first, then build.")
    project = json.loads((ROOT / "default.project.json").read_text(encoding="utf-8"))
    out = ['<roblox version="4">']
    counter = [0]
    for name, spec in project["tree"].items():
        if not name.startswith("$"):
            service = from_project(name, spec)
            if service:
                to_xml(service, out, counter)
    out.append("</roblox>")
    target = ROOT / "build" / "game.rbxlx"
    target.parent.mkdir(exist_ok=True)
    target.write_text("\n".join(out), encoding="utf-8")
    print(f"wrote {target.relative_to(ROOT)} ({counter[0]} instances)")


if __name__ == "__main__":
    main()
