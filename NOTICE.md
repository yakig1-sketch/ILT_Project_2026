# ILT System – licensing notice

Copyright © 2026 Yaki Grossman and the ILT System contributors.

The ILT System is published by the ILT Open-Source Initiative under three sets of terms: one for the code, one for
the content, and a policy for the name and logo. Material made by others keeps its own terms.

## 1. Code: GNU AGPL 3.0 or later

All source code in this repository (`apps/`, `services/`, `packages/`, `infra/`, `tools/`, and the build and
configuration files) is licensed under the **GNU Affero General Public License, version 3 or (at your option) any
later version** (`AGPL-3.0-or-later`). The full text is in [`LICENSE`](LICENSE).

In short: you may use, study, change and share the code. If you distribute a changed version, **or let people use
a changed version over a network** (for example as a web service), you must offer them its complete source code
under the same license.

## 2. Content: Creative Commons Attribution 4.0

The following content, made for the ILT System, is licensed under **Creative Commons Attribution 4.0
International** (`CC-BY-4.0`). The full text is in [`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt).

- The user guides: `packages/help/public/help/` (English, Hebrew and Japanese).
- The intro videos: `Documents/08_Presentations_and_Demos/ILT_Instruction_Demo_v6_No_Avatar_Hebrew_Female_VO.mp4`,
  `ILT_Instruction_Demo_v7_Arc_Hebrew_Female_VO.mp4`, `ILT_Instruction_Demo_v1_English_Female_VO.mp4` and
  `ILT_Instruction_Demo_v2_English_Female_VO.mp4`, and their transcripts (`ILT_Intro_Video_English_Transcript*.docx`).
- The brochure: `Documents/08_Presentations_and_Demos/ILT_Brochure_HE.pdf`.
- The system's specifications and guides: `Documents/01_Requirements/`, `Documents/02_System_Architecture/`,
  `Documents/03_Detailed_Design/` and `Documents/12_Installation/`.

You may share and adapt this content for any purpose, if you give appropriate credit ("ILT System, ILT Open-Source
Initiative", with a link to the project), give a link to the license, and indicate if you made changes. The ILT name
and logo shown in the content are not licensed (see section 3).

## 3. Name and logo

The names **"ILT System"** and **"Invented Letter Task System"** and the **ILT logo** are not licensed under the
AGPL or CC BY. Their use is described in [`TRADEMARKS.md`](TRADEMARKS.md).

## 4. Material not covered by these licenses

The following material is in this repository for the project's work, but it is **not** licensed under the AGPL or
CC BY. It stays under its owners' rights, and may not be reused without their permission:

| Material | Owner |
|---|---|
| `Documents/06_Research_and_Theory/` (published papers and reviews) | Their authors and publishers |
| `Documents/05_Measures/`, `Documents/09_Samples/`, including the ILT task sheets, measure definitions, Hebrew letter sheets and intervention-program materials | The ILT research team, until they agree to a license |
| `Documents/07_Current_Application/` (the previous examiner application) | Its owners |
| `Documents/10_Equipment/` (equipment specifications) | The manufacturers |
| `Documents/04_Development_Plan/` and `Documents/11_Sponsorship/` (plans, internal correspondence, sponsorship requests), and the other presentations and demos in `Documents/08_Presentations_and_Demos/` | Yaki Grossman, all rights reserved, until reviewed |
| The Wacom and WonderNet logos (`apps/landing/sponsors/`) | Wacom Co., Ltd. and WonderNet, as trademarks of their owners |

## 5. Third-party software

The ILT System uses open-source components, each under its own license. The JavaScript packages are under
permissive licenses (MIT, Apache-2.0, ISC, BSD). The Python packages are under permissive licenses, except psycopg
(LGPL-3.0). The installation also runs separate programs in their own containers: PostgreSQL (PostgreSQL License),
TimescaleDB (Apache-2.0 for its core; some features under the Timescale License), SeaweedFS (Apache-2.0), Caddy
(Apache-2.0), go2rtc (MIT) and cloudflared (Apache-2.0). Their licenses apply to them, not the AGPL.

## Contact

ILT Open-Source Initiative · yakig@penflow.com
