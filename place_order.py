from ib_insync import *

# --- 1. 连接设置 ---
ib = IB()
# 注意：一定要确认 TWS 已登录模拟盘，且端口是 7497
try:
    ib.connect('127.0.0.1', 7497, clientId=2)  # 这里用 clientId=2，避免和刚才的测试代码冲突
    print("✅ 连接成功，准备下单...")
except Exception as e:
    print(f"❌ 连接失败: {e}")
    exit()

# --- 2. 定义合约 (Contract) ---
# 我们告诉 IB：我们要交易 "AAPL" (苹果公司)，在 "SMART" (智能路由) 交易所，用 "USD" (美元)
contract = Stock('AAPL', 'SMART', 'USD')

# 关键步骤：让 IB 帮我们补充合约的细节（比如唯一的 conId），确保没有拼写错误
ib.qualifyContracts(contract)
print(f"📉 已锁定合约: {contract.localSymbol} (ID: {contract.conId})")

# --- 3. 创建订单 (Order) ---
# MarketOrder = 市价单 (不讲价，立即成交)
# 'BUY' = 买入
# 1 = 数量 (1股)
order = MarketOrder('BUY', 1)

# --- 4. 发送订单 (Place Order) ---
print("🚀 正在发送订单...")
trade = ib.placeOrder(contract, order)

# --- 5. 实时监控订单状态 ---
# 订单发出去后，我们需要盯着它看几秒钟，直到它成交
for _ in range(5):  # 循环检查5次
    ib.sleep(1)  # 每次暂停1秒，同时保持与服务器通讯
    status = trade.orderStatus.status
    print(f"⏳ 订单状态: {status}")

    if status == 'Filled':
        print(f"🎉 成交了！以 {trade.orderStatus.avgFillPrice} 美元买入 1 股 AAPL")
        break

# --- 6. 结束 ---
ib.disconnect()
print("👋 交易完成，连接已断开")