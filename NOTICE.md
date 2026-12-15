# NOTICE

This repository is a fork of **AtmoLight** by the MediaPortal community:

- Upstream: https://github.com/ambilight-4-mediaportal/AtmoLight
- Imported commit: 247ed40 ("AtmoLight MP2 2.3.0.0", 22 December 2016; MP1 plugin 1.18.6.0)
- License: see the upstream repository

Changes made by the MediaPortal 1.39 port (gheitmann, 15 December 2026):

- `AtmoLight.MediaPortal1` and `AtmoLight.Core` target .NET Framework 4.7.2 and build AnyCPU
  (`Platform=AnyCPU`, output in `bin\Release`), referencing the MediaPortal 1.39.0.0 assemblies.
- Frame capture in `AtmoLight.MediaPortal1/Plugin.cs` now uses SharpDX.Direct3D9
  (`Surface.CreateRenderTarget`, `StretchRectangle`, `Surface.ToStream`) instead of Managed
  DirectX (`Microsoft.DirectX.Direct3D.Surface`, `SurfaceLoader`), and reads the `IntPtr`
  surface passed by the 1.39 `FrameGrabber.NewFrameHandler`.
- Refresh rate detection uses `GUIGraphicsContext.Direct3D.Adapters` / `SharpDX` capabilities
  instead of Managed DirectX `Manager.Adapters`.
- The native C++ helper `AtmoDXUtil.dll` (x86-only `StretchRect` wrapper) is no longer
  referenced or shipped; the unused SlimDX `DXCapture.cs` file was removed.
- `CompatibleVersion` changed from `1.1.6.27652` to `1.39.0.0`; versions bumped to
  AtmoLight.MediaPortal1 1.18.6.999 and AtmoLight.Core 3.0.1.0.
- Added build/package scripts, 1.39 package manifest, documentation and the port worksheet.
- `Packages/Google.ProtocolBuffers.2.4.1.521` is restored from NuGet at build time and not
  part of the repository changes.
