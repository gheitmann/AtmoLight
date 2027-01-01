## Original project

- Original repository: https://github.com/ambilight-4-mediaportal/AtmoLight
- Original author(s): Lightning303, Rick164 and contributors
- Licence: No standalone licence file was found in the upstream repository; all rights remain with the authors.
- This repository is an unofficial MediaPortal 1.39 port maintained by the
  Mediaportal-Plugin-Team. All credit for the original work remains with its authors.

AtmoLight MediaPortal Plugin
============================

AtmoLight is a plugin for MediaPortal1 and MediaPortal2 to add support for ambilight systems.


## Features

 * __Control__ your Amibilight from within MediaPortal
 * Support for different targets: __[AmbiBox](http://www.ambibox.ru/en/index.php/Main_Page)__, __[AtmoOrb](https://github.com/ambilight-4-mediaportal/AtmoOrb)__,  __[AtmoWin](https://github.com/ambilight-4-mediaportal/AtmoWin)__, __[Boblight](https://code.google.com/p/boblight/)__, __[Hue](https://github.com/ambilight-4-mediaportal/AtmoHue)__ and __[Hyperion](https://github.com/tvdzwan/hyperion)__
 * Ability to use __more than one__ target __at the same time__
 * __Internal capture mode__ to reduce cpu load
 * Change effects __automatically__, depending on the media type that is playing
 * Use your __remote control__ to toggle leds, change the profile of your target software or open up the context menu (only MediaPortal1)
 * Setting to lower the capture frequency for lower end pcs
 * __Delay option__, that lets you add a delay before the current picture gets displayed on the leds
 * __Blackbar detection__ and __removal__
 * __GIF reader__ effect, where users can define a gif file which then gets played back on the leds
 * __VU meter effect__, watch a nice light show while listening to your music
 * Define a timeframe in which your ambilight should be deactivated


## Useful Links

 * [Frequently Asked Questions](https://github.com/ambilight-4-mediaportal/AtmoLight/wiki/Frequently-Asked-Questions)
 * [Download Archive](https://github.com/ambilight-4-mediaportal/Binaries/tree/master/AtmoLight%20for%20MediaPortal)
 * [Patched MediaPortal.exe Archive](https://ambilight-4-mediaportal.googlecode.com/git/MediaPortal/MediaPortal.exe/)
 * [IRC Webchat (#ambilight4mediaportal @ freenode)](http://webchat.freenode.net/)
 * [AtmoLight for MediaPortal 1 Forum thread](http://forum.team-mediaportal.com/threads/atmolight-1-13-0-0-2014-06-17.125633/)
 * [AtmoLight for MediaPortal 2 Forum thread](http://forum.team-mediaportal.com/threads/atmolight-2-0-0-0-beta-1-for-mediaportal2-development-discussion-test-version-thread.125674/)
 * [AtmoWin Forum thread](http://forum.team-mediaportal.com/threads/atmowin-release-thread-no-bug-support.125361/)
 * [AtmoHue Forum thread](http://forum.team-mediaportal.com/threads/atmohue-beta-philips-hue-support-for-atmolight-atmowin.128252/)
 * [AtmoWakeHelper Forum thread](http://forum.team-mediaportal.com/threads/solution-for-auto-com-reconnect-on-sleep-resume-beta4.126160/)

## MediaPortal 1.39 port (unofficial, 1.18.6.999)

This fork contains an unofficial **MediaPortal 1.39** port of the MP1 plugin and its core library
(upstream 1.18.6.0): both projects are AnyCPU (.NET 4.7.2, `CompatibleVersion("1.39.0.0", "1.1.6.27652")`),
frame capture uses **SharpDX.Direct3D9** instead of Managed DirectX, the SlimDX capture class and the
native x86 `AtmoDXUtil.dll` helper were removed. Release package:
`dist/AtmoLight-1.18.6.999-MP139.mpe1` (10 files, 418,104 B, SHA-256
`5d7ec93f50d266184274030e0b251ccf3b64d43f044a8d9bbad214c90ef4756c`). Verified in the portable
MediaPortal 1.39 x64 and x86 clients (plugin and core load and start; API receiver starts). Details:
`docs/ATMOLIGHT-WORKSHEET.md`, build/package: `tools/build.py`, `tools/build_template.py`,
`tools/package.py` (package needs the `Google.ProtocolBuffers 2.4.1.521` NuGet package in `Packages/`).
