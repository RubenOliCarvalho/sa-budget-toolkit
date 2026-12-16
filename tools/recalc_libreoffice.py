"""Recalculate a workbook in LibreOffice (headless, via UNO) and dump every cell value as JSON.

Usage: <LibreOffice's python> tools/recalc_libreoffice.py WORKBOOK.xlsx OUT.json

Run it with a Python that can `import uno`: on Ubuntu /usr/bin/python3 with
python3-uno; on Windows "C:/Program Files/LibreOffice/program/python.exe".
Set SOFFICE to the soffice binary if it is not on PATH.
Errors are written as "#ERROR <code>".
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import uno
from com.sun.star.beans import PropertyValue

ERROR_RESULT = 4          # com.sun.star.sheet.FormulaResult.ERROR


def prop(name, value):
    p = PropertyValue()
    p.Name, p.Value = name, value
    return p


def soffice_path():
    if os.environ.get("SOFFICE"):
        return os.environ["SOFFICE"]
    here = Path(sys.executable).parent / ("soffice.exe" if os.name == "nt" else "soffice")
    return str(here) if here.exists() else shutil.which("soffice") or "soffice"


def connect(port):
    local = uno.getComponentContext()
    resolver = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
    for _ in range(120):
        try:
            return resolver.resolve(f"uno:socket,host=127.0.0.1,port={port};urp;StarOffice.ComponentContext")
        except Exception:
            time.sleep(0.5)
    raise RuntimeError("LibreOffice did not start")


def col_name(n):
    s = ""
    n += 1
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def dump(path):
    port = 2002 + os.getpid() % 1000
    profile = Path(tempfile.mkdtemp()).as_uri()
    proc = subprocess.Popen([
        soffice_path(), "--headless", "--invisible", "--norestore", "--nologo",
        f"-env:UserInstallation={profile}",
        f"--accept=socket,host=127.0.0.1,port={port};urp;",
    ])
    try:
        ctx = connect(port)
        desktop = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
        url = Path(path).resolve().as_uri()
        doc = desktop.loadComponentFromURL(url, "_blank", 0, (prop("Hidden", True), prop("ReadOnly", True)))
        doc.calculateAll()
        out = {}
        sheets = doc.Sheets
        for k in range(sheets.Count):
            sh = sheets.getByIndex(k)
            name = sh.Name.upper()
            cur = sh.createCursor()
            cur.gotoEndOfUsedArea(False)
            last_col, last_row = cur.RangeAddress.EndColumn, cur.RangeAddress.EndRow
            data = sh.getCellRangeByPosition(0, 0, last_col, last_row).getDataArray()
            for r, row in enumerate(data):
                for c, v in enumerate(row):
                    if v == "":
                        cell = sh.getCellByPosition(c, r)
                        if cell.getType().value == "EMPTY":
                            continue
                    out[f"{name}!{col_name(c)}{r + 1}"] = v
            errors = sh.queryFormulaCells(ERROR_RESULT)
            for addr in errors.RangeAddresses:
                for r in range(addr.StartRow, addr.EndRow + 1):
                    for c in range(addr.StartColumn, addr.EndColumn + 1):
                        cell = sh.getCellByPosition(c, r)
                        out[f"{name}!{col_name(c)}{r + 1}"] = f"#ERROR {cell.getError()}"
        doc.close(True)
        return out
    finally:
        try:
            desktop.terminate()
        except Exception:
            pass
        try:
            proc.wait(timeout=30)
        except subprocess.TimeoutExpired:
            proc.kill()


if __name__ == "__main__":
    result = dump(sys.argv[1])
    Path(sys.argv[2]).write_text(json.dumps(result), encoding="utf-8")
    print(f"{len(result)} cells")
