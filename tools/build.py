# -*- coding: utf-8 -*-
"""Build AtmoLight.Core and AtmoLight.MediaPortal1 (AnyCPU, .NET 4.7.2) against MediaPortal 1.39."""
from __future__ import annotations

import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MSBUILD_CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft Visual Studio\18\BuildTools\MSBuild\Current\Bin\MSBuild.exe",
    r"C:\Program Files\Microsoft Visual Studio\2022\BuildTools\MSBuild\Current\Bin\MSBuild.exe",
    r"C:\Program Files\Microsoft Visual Studio\2022\Community\MSBuild\Current\Bin\MSBuild.exe",
]


def main() -> None:
    msbuild = next((p for p in MSBUILD_CANDIDATES if os.path.isfile(p)), "msbuild")
    refasm = r"C:\OpenCode\mp-tools\refasm\pkg\build\\"
    for proj in ("AtmoLight.Core\\AtmoLight.Core.csproj", "AtmoLight.MediaPortal1\\AtmoLight.MediaPortal1.csproj"):
        cmd = [msbuild, os.path.join(ROOT, proj), "/nologo", "/v:q", "/p:Configuration=Release",
               "/p:Platform=AnyCPU", "/p:TargetFrameworkRootPath=" + refasm, "/t:Rebuild"]
        print(" ".join(cmd))
        res = subprocess.run(cmd)
        if res.returncode != 0:
            raise SystemExit(res.returncode)
    print("built: AtmoLight.MediaPortal1.dll & AtmoLight.Core.dll in bin\\Release")


if __name__ == "__main__":
    main()
