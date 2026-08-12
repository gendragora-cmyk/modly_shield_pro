# 🏗️ Packaging Modly Shield Pro as a Windows .exe

Guide to transform `app.py` into a single Windows 11 executable using PyInstaller.

## 1. Install dependencies

In PowerShell, inside the project folder:

```powershell
pip install customtkinter pyinstaller
```

## 2. Build command (single-file executable)

```powershell
pyinstaller --noconfirm --onefile --windowed `
  --name "ModlyShieldPro" `
  --icon "icon.ico" `
  --collect-all "customtkinter" `
  --hidden-import "darkdetect" `
  --exclude-module "numpy" `
  --exclude-module "pandas" `
  --exclude-module "matplotlib" `
  --exclude-module "scipy" `
  --exclude-module "Pillow" `
  --exclude-module "psutil" `
  --exclude-module "tornado" `
  --exclude-module "jupyter" `
  --exclude-module "IPython" `
  app.py
```

## 3. Output

After building, the final executable will be at:

```
dist\ModlyShieldPro.exe
```

## 4. Custom icon

The project already includes `icon.ico` (multi-resolution, 16px–256px). The build command above already points to it. If you replace it later, refresh Windows icon cache with:

```powershell
ie4uinit.exe -show
```

## 5. Testing

Before distributing, test the `.exe` on a clean Windows machine (no Python installed) to confirm:
- The UI opens with the correct theme
- Backup/restore buttons find the Modly root folder correctly (`ModlyShieldPro.exe` must be placed inside the `Modly` folder)

## 6. Automated build script

If you don’t want to type the long command, use `build.ps1`:

```powershell
.\build.ps1
```

## Troubleshooting: "ordinal not found" / DLL conflicts

This is a classic PyInstaller DLL conflict on Windows. This project now:
1. Prioritizes the PyInstaller temporary directory on `PATH` before importing `tkinter`.
2. Removes unnecessary modules that bring conflicting DLLs.
3. Uses `--collect-all customtkinter` to embed assets reliably.
4. Uses `sys.executable` in frozen mode so `root_dir` points to the actual `.exe` location instead of the temporary `_MEIxxxxx` folder.
