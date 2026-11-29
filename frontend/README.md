# 有度 Web 工作台

Web 工作台复用 FastAPI 的会话、账本和确认接口，展示账单、转账、卡片结果及交易明细。比赛演示的登录、AI 理财需求、产品推荐、申赎和 TOTP 交互统一使用项目根目录的桌面入口。

## 启动

安装根目录依赖后执行：

```powershell
.\.venv\Scripts\python.exe -m uvicorn frontend.dev_app:create_app --factory --app-dir src --host 127.0.0.1 --port 8021 --workers 1 --no-access-log
```

浏览器打开 http://127.0.0.1:8021/，点击“开始演示”。此入口使用自己的固定演示账本和短期会话，便于单独验证接口。

## 通信与确认

`agent-client.mjs` 解析 POST fetch/SSE 的中文分片、心跳和多行数据。确认请求绑定当前线程和挑战，业务身份由服务端注入。界面区分等待确认、认证、执行、完成和失败状态；重试沿用原确认，由服务端验证幂等。业务文字通过 textContent 显示。

## 检查

```powershell
node --test frontend/tests/*.test.mjs
.\.venv\Scripts\python.exe scripts/smoke_api.py
```

前端回归共 46 项，涵盖 SSE、确认、重试、卡片和展示模型。
