# Third-Party Notices

Taxo / Driver Worktime includes or can be distributed with third-party software. Those components remain the property of their respective copyright holders and are governed by their own licenses.

The Taxo proprietary license does **not** replace, restrict, or relicense third-party components.

Direct Python dependencies currently declared by the project include:

- python-docx
- openpyxl
- reportlab
- Pillow
- pypdfium2 (Apache-2.0 / BSD-3-Clause) with PDFium (BSD-3-Clause)
- pypdf (BSD-3-Clause)
- opencv-python-headless
- pywin32 on Windows

Python itself, Tk/Tkinter, packaging/build tools, operating-system libraries, codecs, fonts, and transitive dependencies may also have separate copyright and licensing terms.

For an executable distribution, the applicable third-party license notices must be preserved as required by those projects. The authoritative package versions used by a Taxo source release are listed in `requirements.txt` and the build configuration.

**Taxo original materials:** Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved.

See [LICENSE.md](LICENSE.md) for the Taxo proprietary license.

## Inno Setup build tooling and Simplified Chinese messages

Taxo's Windows installers are built with Inno Setup. The repository vendors the official Simplified Chinese message file at `packaging/installer/ChineseSimplified.isl` because the Inno Setup 6 package used by the cloud runner does not bundle that official translation. The file is sourced from the upstream `jrsoftware/issrc` project and retains its upstream maintainer notices. Inno Setup is distributed under the Inno Setup License, which permits use, modification, and redistribution subject to its conditions.
