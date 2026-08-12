1: <div align="center">
2: 
3: # 🛡️ Modly Shield Pro
4: 
5: **Professional backup, restore, and diagnostics suite for Modly**
6: 
7: ![Version](https://img.shields.io/badge/version-1.1.0-blue?style=for-the-badge)
8: ![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)
9: ![Platform](https://img.shields.io/badge/platform-Windows%2011-0078D6?style=for-the-badge&logo=windows11&logoColor=white)
10: ![Python](https://img.shields.io/badge/python-3.10%2B-yellow?style=for-the-badge&logo=python&logoColor=white)
11: 
12: </div>
13: 
14: ---
15: 
16: ## 📖 About
17: 
18: **Modly Shield Pro** is a desktop tool with a modern graphical interface
19: (Windows 11 Dark Mode style), created to protect and diagnose local
20: **Modly** installations. It automates incremental backups of your working folders,
21: allows quick restores, and provides a "boot reset" for when Modly's internal
22: Python environment gets corrupted.
23: 
24: ## ✨ Features
25: 
26: - 🛡️ **Incremental backup** of `Documents`, `extensions`, `models`,
27:   `workflows`, and `workspace` folders
28: - ⚡ **Quick restore** from the latest local backup
29: - 🔥 **Boot reset** — removes the corrupted Python environment from Modly
30:   (with automatic safety backup before deleting)
31: - 🔍 **Error diagnostics** — locates and displays the last 20 lines of
32:   `error.log` files found in the Modly root and `%APPDATA%`
33: - 🎨 **Dynamic color themes** (Blue, Green, Orange, Purple)
34: - 📊 **Indeterminate progress bar** during long operations
35: - 🟢 **Status indicators** showing whether Modly and a backup were detected
36: - 📟 Terminal-style embedded console with real-time logging
37: - 🚀 **Splash screen** on startup
38: - 🎨 **Custom icon** — branded desktop experience
39: 
40: ## 🖥️ Requirements
41: 
42: - Windows 11 (recommended) or Windows 10
43: - Python 3.10 or higher (only if running from source code)
44: - [`customtkinter`](https://github.com/TomSchimansky/CustomTkinter) library
45: 
46: ## 📦 Installation
47: 
48: ### Option A — Executable (recommended for end users)
49: 
50: 1. Download the latest `.exe` in the [Releases](../../releases) section
51: 2. Place `ModlyShieldPro.exe` inside the **Modly** installation folder
52: 3. Double-click to open — no Python installation needed
53: 
54: ### Option B — Source code
55: 
56: ```bash
57: git clone https://github.com/gendragora-cmyk/modly-shield-pro.git
58: cd modly-shield-pro
59: pip install customtkinter
60: python app.py
61: ```
62: 
63: ## 🚀 How to Use
64: 
65: 1. Open Modly Shield Pro from the Modly root folder (e.g., `E:\Modly`)
66: 2. Click **🛡️ Create/Update Backup** regularly, and always before
66:    BETA updates
67: 3. If something breaks, use **⚡ Quick Restore** to recover your files
68: 4. In severe cases of Python environment corruption, use **🔥 Boot Reset**
69:    (this creates an automatic backup before deleting)
70: 5. Use **🔍 Error Diagnostics** to investigate the cause of a failure
71: 6. Consult **❓ Help / License** for the full EULA
72: 
73: ## ⚠️ Important
74: 
75: **This tool must be placed inside the `Modly` folder.**
76: The Modly installation folder is usually named `Modly` and must contain
77: the subfolders: `Documents`, `extensions`, `models`, `workflows`, and `workspace`.
78: If the tool cannot find these folders, it will show an error and refuse to run.
79: 
80: This software is distributed free of charge, **"as is"**, without
81: warranties. The restore and boot reset functions permanently remove
82: directories — always keep an external backup in addition to the local
83: backup created by this tool. See the full [EULA](#) inside the
84: app and the [MIT license](LICENSE).
85: 
86: ## 📄 License
87: 
88: Distributed under the MIT license. See [`LICENSE`](LICENSE) for more details.
89: 
90: ---
91: 
92: <div align="center">
93: Made with 🛡️ for the Modly AI creator community
94: </div>
