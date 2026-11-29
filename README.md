# 有度：银行 AI 智能体

有度提供智能转账、账单分析、卡片管理和理财模拟。桌面采用 PySide6，业务服务采用 FastAPI、LangGraph 和 SQLite。对话和页面共用同一业务规则，办理结果可在订单与流水核对。

## 安装和启动

首次安装需要联网。运行桌面端只需 Python，运行前端测试还需要 Node.js。

### macOS

在 Mac 上安装 Python 3.11，在终端进入项目目录后执行：

```bash
bash scripts/setup-macos.sh
./start-desktop.command
```

首次安装会创建项目专用的 `.venv`。之后可在 Finder 中双击 `start-desktop.command`。如果下载 ZIP 后脚本没有执行权限，可以运行 `bash start-desktop.command`。

新账本默认保存在 `~/Library/Application Support/BankAgent/bankagent.sqlite3`。如需指定位置，在启动前设置 `BANKAGENT_DB_PATH`。绑定手机验证器时，有度通过当前用户的登录钥匙串保护动态码密钥；已在 Windows 上绑定的验证器只能在原 Windows 用户环境中使用。

### Windows

安装 Python 3.10。

在本目录打开 PowerShell：

```powershell
.\scripts\setup-desktop.ps1
.\start-desktop.cmd
```

安装脚本创建 `.venv`、安装依赖并构建 `Youdu.exe`。构建使用 Windows .NET Framework C# 编译器；此后可双击 `Youdu.exe` 启动。

首次使用在登录页注册账号，设置登录密码和交易密码，办理并激活本地卡片。在账户页面绑定手机验证器 TOTP。模型密钥在本地配置。

## 模型和账本配置

Mac 的默认终端 zsh 可以通过以下命令启用模型，地址和模型名请换成供应商提供的值。密钥在终端中隐藏输入，设置后请从同一终端启动。

```zsh
export BANKAGENT_MODEL_BASE_URL='供应商 API 地址'
export BANKAGENT_MODEL_NAME='模型名称'
read -rs 'BANKAGENT_MODEL_API_KEY?模型 API 密钥：' && echo
export BANKAGENT_MODEL_API_KEY
./start-desktop.command
```

Windows 用户可在 PowerShell 中设置环境变量。模型供应商应支持工具调用。

```powershell
$env:BANKAGENT_DB_PATH = Join-Path $env:LOCALAPPDATA 'YouduCompetition\competition.sqlite3'
$env:BANKAGENT_MODEL_BASE_URL = '供应商 API 地址'
$env:BANKAGENT_MODEL_NAME = '模型名称'
$modelSecret = Read-Host '模型 API 密钥' -AsSecureString
$env:BANKAGENT_MODEL_API_KEY = [System.Net.NetworkCredential]::new('', $modelSecret).Password
$modelSecret = $null
.\start-desktop.cmd
```

配置成功后界面显示真实模型模式。未配置模型时可使用离线规则和业务表单。已完成交易、持仓及订单保存在指定账本，重启后继续使用。

## 业务功能

| 场景 | 主要能力 | 结果核对 |
| --- | --- | --- |
| 智能转账 | 对象解析、缺项补全、确认、交易密码与分级认证 | 双方余额和资金流水 |
| 账单分析 | 时间、类别和金额筛选，连续追问与分类汇总 | 交易明细和关联编号 |
| 卡片管理 | 开户办卡、激活、入金、消费、限额、冻结与解冻 | 账户余额、卡状态和限额 |
| 理财模拟 | AI需求对话、10款真实产品、最多2款优先推荐、申购与赎回 | 推荐理由、持仓、订单和到账流水 |

模型负责理解需求与工具调用，服务端负责可信身份、规则校验和执行。写操作先形成候选，由用户确认后办理；修改执行参数后重新确认。对话与业务页面共用同一套服务。

转账当日累计超过1000元，以及任意金额理财申购，采用交易密码和TOTP。卡片状态直接约束消费与付款；已提交交易、订单及流水持久保存。

理财保留表单修改入口，推荐按风险、持有要求和已核实常规费率比较。产品合同、收益指标、日期和来源保存在 `docs/产品资料.json`，披露资料核验日期为2026-11-01。模拟净值1元，不计收益、亏损及费用，模拟工作日排除周末。

## 演示案例

在独立账本中创建张伟和王芳两个客户，办卡并激活。张伟入金 10,000 元，准备餐厅 120 元、咖啡 35 元、地铁 20 元、书店 180 元四笔消费，可用余额为 9,645 元。

1. 向王芳本地卡号转账 300 元，可用 9,345 元。再准备 1,200 元，当日累计 1,500 元需要 TOTP；取消后余额不变。
2. 查询本月消费、只看餐饮、超过 100 元，逐步得到餐厅 120 元记录。冻结卡片后消费 20 元被拒绝；确认解冻。
3. 理财预算 2,000 元，三年内不用，开销和备用金已预留；收入稳定、无还款压力、非借款；接受波动及本金亏损，对生活还款无影响，无经验，选择综合比较。
4. 保存需求后，优先推荐华夏现金 3 号 A 和交银安鑫 30 天 4 号 D，查看推荐理由、其余备选和产品详情。表单可修改需求。
5. 模拟申购华夏现金 3 号 A，金额 1,000 元。提交后可用 8,345 元、冻结 1,000 元；推进确认后持仓 1,000 元。
6. 赎回 400 份。确认后持仓 600 元、待到账 400 元；到账后可用 8,745 元、持仓 600 元、待到账 0 元。
7. 核对订单事件、卡片限额及 400 元入账关联流水。

演示日期从 2026-10-18 开始，固定用钱日期为 2029-10-17。详细步骤见 `docs/有度-部署说明与测试报告.txt`。

## 验证

```powershell
.\scripts\check.ps1
.\.venv\Scripts\python.exe scripts/smoke_api.py
.\.venv\Scripts\python.exe scripts/audit_wealth.py --output .desktop-tmp/review-wealth
.\.venv\Scripts\python.exe scripts/audit_wealth_recommendations.py --output .desktop-tmp/review-recommendations
```

2026-11-02 验证结果：940 项 Python 测试、46 项 Node 测试通过，依赖检查与 HTTP smoke 通过。测试涵盖需求对话、排序、预算、订单、认证、幂等和并发等规则。

## 源码结构

| 目录 | 内容 |
| --- | --- |
| `desktop/` | 登录、对话、理财卡片、需求表单、持仓、订单和桌面资源 |
| `src/bankagent/agent/` | 模型工具回路、需求对话、场景编排与确认 |
| `src/bankagent/api/` | HTTP、SSE、会话与认证 |
| `src/bankagent/banking/` | 账本、产品筛选、推荐排序、订单状态机和 SQLite 存储 |
| `frontend/` | Web 工作台与前端测试 |
| `tests/`、`scripts/` | 自动化回归、部署和复验入口 |
| `docs/` | 技术、部署、安全与产品资料 |

业务源码版本：ee642f8bb406ae23c88af7af47b7bf1855088e9a
