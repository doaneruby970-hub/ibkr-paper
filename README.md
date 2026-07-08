# IBKR Paper Trading

基于 ib_insync 的 Interactive Brokers 模拟盘（纸交易）Python 自动化脚本集合。

## 功能特性

- **TWS 连接测试** — 验证本机与 TWS 模拟盘 API（端口 7497）的连通性，读取账户净资产和服务器时间
- **市价单下单** — 对指定美股（默认 AAPL）提交市价买入单，实时监控订单状态直至成交
- **交易监控机器人** — 长时间运行的自动化脚本，包含以下能力：
  - 自动检测美国东部交易时段（04:00–20:00 ET），周末自动待机
  - 断线自动重连
  - 每日交易状态自动重置
  - 实时获取标的最新报价
  - 可扩展的交易策略框架（当前为价格阈值触发买入的演示逻辑）

## 环境要求

- Python 3.7+
- Interactive Brokers TWS（Trader Workstation）或 IB Gateway 已安装并登录模拟盘账户
- TWS API 设置中启用套接字连接，并确认端口为 7497

## 安装

```bash
git clone https://github.com/your-org/ibkr-paper.git
cd ibkr-paper
pip install ib_insync pytz
```

## 配置

在 TWS 中完成以下设置（File → Global Configuration → API → Settings）：

1. 勾选 **Enable ActiveX and Socket Clients**
2. 确认 **Socket Port** 为 `7497`（模拟盘默认端口；实盘为 `7496`）
3. 勾选 **Allow connections from localhost only**（推荐，安全）
4. 如需调试，可勾选 **Include market data in API log**

脚本无需 `.env` 文件，所有配置直接硬编码在脚本中：
- 连接地址：`127.0.0.1`
- 端口：`7497`
- 标的：`AAPL`
- 交易所路由：`SMART`
- 货币：`USD`

如需修改标的或参数，直接编辑对应脚本中的变量即可。

## 使用方式

**1. 连接测试**

确认 TWS 已启动并登录模拟盘后运行：

```bash
python connect_test.py
```

成功时会输出账户净资产（NetLiquidation）和服务器当前时间。

**2. 下市价单**

```bash
python place_order.py
```

以市价买入 1 股 AAPL，控制台实时打印订单状态（PendingSubmit → Submitted → Filled）。

**3. 运行监控机器人**

```bash
python limit_order_test.py
```

进入无限循环监控模式。交易时段内每 10 秒检查一次价格，休市时段每 5 秒输出待机状态。按 `Ctrl+C` 停止。

## 注意事项

- 所有脚本均连接模拟盘端口 **7497**。实盘交易请改用端口 7496，并充分测试后再切换
- `clientId` 在每个脚本中已硬编码为不同值（0、1、2），避免同一 TWS 会话中同时运行多个脚本时发生冲突
- `limit_order_test.py` 文件名虽有 "limit_order" 字样，但当前代码中的下单逻辑被注释掉了，实际为一个可扩展的交易监控框架；策略核心在 `execute_trade_logic()` 函数中，替换该函数即可接入自定义策略
- 非美国东部交易时段运行 `limit_order_test.py` 会持续输出 `💤 待机中` 日志，属正常行为
- 本项目不包含 `requirements.txt`，依赖仅 `ib_insync` 和 `pytz` 两个第三方包
