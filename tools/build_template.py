# -*- coding: utf-8 -*-
"""Build the MediaPortal 1.39 package template for AtmoLight 1.18.6.999.

Reads the upstream MPEI/AtmoLight.xmp2 manifest and updates version/metadata,
payload paths (AnyCPU builds, no native AtmoDXUtil.dll) and the package name.
Output: packaging/template.xml (index with MpeIndex -> packaging/indexed.xml).
"""
from __future__ import annotations

import os
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "MPEI", "AtmoLight.xmp2")
OUT_DIR = os.path.join(ROOT, "packaging")
OUT = os.path.join(OUT_DIR, "template.xml")


def set_text(parent, tag, value):
    el = parent.find(tag)
    if el is None:
        el = ET.SubElement(parent, tag)
    el.text = value
    return el


def fix_path(item):
    """Returns True when the item is the native AtmoDXUtil helper and should be removed."""
    local = item.findtext("LocalFileName") or ""
    dest = item.findtext("DestinationFilename") or ""
    if "AtmoDXUtil" in local or "AtmoDXUtil" in dest:
        return True
    if local.lower().endswith("atmolight.mediaportal1.dll"):
        set_text(item, "LocalFileName", r"..\AtmoLight.MediaPortal1\bin\Release\AtmoLight.MediaPortal1.dll")
    elif local.endswith("extension_settings.xml") and local.replace("/", "\\").startswith("settings\\"):
        set_text(item, "LocalFileName", r"..\MPEI\settings\extension_settings.xml")
    return False


def main():
    tree = ET.parse(SRC)
    root = tree.getroot()
    gi = root.find("GeneralInfo")
    set_text(gi, "Name", "AtmoLight 1.18.6.999 (MP 1.39)")
    set_text(gi, "Author", "gemx, Angie05, Rick164, legnod, azzuro, BassFan, Lightning303, HomeY, Sebastiii, popy; MediaPortal 1.39 SharpDX port by gheitmann")
    set_text(gi, "HomePage", "https://github.com/gheitmann/AtmoLight")
    set_text(gi, "UpdateUrl", "")
    set_text(gi, "OnlineLocation", "")
    set_text(gi, "Location", "")
    set_text(gi, "ReleaseDate", "2026-12-15T12:00:00")
    set_text(gi, "PlatformCompatibility", "AnyCPU")
    ver = gi.find("Version")
    for tag, value in zip(("Major", "Minor", "Build", "Revision"), (1, 18, 6, 999)):
        set_text(ver, tag, str(value))
    set_text(gi, "ExtensionDescription",
             "AtmoLight is a MediaPortal 1 process plugin that interfaces with ambilight systems and "
             "brings Ambilight to MediaPortal 1.39 (AnyCPU, x86 + x64). Targets include AmbiBox, AtmoOrb, "
             "Hyperion, AtmoWin and others; internal screen/frame capture is implemented with SharpDX "
             "(Direct3D9), no SlimDX or Managed DirectX and no native AtmoDXUtil.dll. Unofficial 1.39 port "
             "of github.com/ambilight-4-mediaportal/AtmoLight.")
    set_text(gi, "VersionDescription",
             "1.18.6.999: MediaPortal 1.39 port of upstream 1.18.6.0. AtmoLight.MediaPortal1.dll 1.18.6.999 "
             "and AtmoLight.Core.dll 3.0.1.0 are AnyCPU (.NET 4.7.2); CompatibleVersion 1.39.0.0. Frame "
             "capture uses SharpDX.Direct3D9 (Surface.CreateRenderTarget/StretchRectangle/ToStream, same "
             "pattern as the AtmoLight MP2 SharpDX code) and reads the FrameGrabber IntPtr surface; the "
             "native C++ helper AtmoDXUtil.dll and the unused SlimDX DXCapture.cs were removed. Refresh rate "
             "detection uses GUIGraphicsContext.Direct3D adapters. Runtime tests: x64 and x86 MediaPortal "
             "1.39 clients load AtmoLight.Core 3.0.1.0 and AtmoLight.MediaPortal1 1.18.6.999 and start the "
             "plugin ('AtmoLight: Version 1.18.6.999', 'Core Version 3.0.1.0', event handler initialised, "
             "API multicast receiver started); only expected log error in the clean test clients is the "
             "missing AtmoWinA.exe of the default target. Frame capture itself was not exercised without "
             "video playback and a configured LED target.")

    removed = 0
    for group in root.findall("Groups/Items/GroupItem"):
        items = group.find("Files/Items")
        if items is None:
            continue
        for item in list(items.findall("FileItem")):
            if fix_path(item):
                items.remove(item)
                removed += 1
    ufl = root.find("UniqueFileList/Items")
    if ufl is not None:
        for item in list(ufl.findall("FileItem")):
            if fix_path(item):
                ufl.remove(item)
    print("removed native items:", removed)
    root.attrib.clear()
    os.makedirs(OUT_DIR, exist_ok=True)
    tree.write(OUT, encoding="utf-8", xml_declaration=True)
    print("template:", OUT, "version 1.18.6.999")


if __name__ == "__main__":
    main()
