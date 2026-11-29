# 有度应用资源

`youdu.png` 是应用的绿色机器人图标原图，`youdu-app.ico` 包含 16、24、32、48、64、128、256 像素尺寸，供 Windows 启动器和 Qt 窗口使用。

在项目根目录执行以下命令生成图标和启动器：

```powershell
.\.venv\Scripts\python.exe scripts/build-app-icon.py
.\scripts\build-desktop-launcher.ps1
```

启动器按自身目录查找 `.venv/Scripts/pythonw.exe` 和 `desktop/app.py`，继承模型及账本配置。应用窗口使用 `Youdu.BankAgent.Desktop` 标识。
