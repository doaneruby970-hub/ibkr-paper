import asyncio
from ib_insync import *
import datetime
import pytz

# --- 全局变量 ---
ib = IB()
has_traded_today = False
current_date = datetime.date.today()


def connect_to_tws():
    if ib.isConnected():
        return True
    try:
        # 连接时打印个提示
        print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] 🔄 正在连接 TWS...")
        ib.connect('127.0.0.1', 7497, clientId=0)
        print("✅ TWS 连接成功！")
        return True
    except Exception as e:
        print(f"❌ 连接失败 (5秒后重试): {e}")
        ib.sleep(5)
        return False


def is_trading_session_valid():
    """判断是否为交易时间 (04:00 - 20:00 美东时间)"""
    et_tz = pytz.timezone('US/Eastern')
    now_et = datetime.datetime.now(et_tz)
    # 周末检查：如果是周六(5)或周日(6)，直接返回 False
    if now_et.weekday() >= 5:
        return False, "周末休市"

    start_time = now_et.replace(hour=4, minute=0, second=0, microsecond=0)
    end_time = now_et.replace(hour=20, minute=0, second=0, microsecond=0)

    if start_time <= now_et < end_time:
        return True, "交易时段"
    else:
        return False, "夜盘时段"


def execute_trade_logic(ticker):
    global has_traded_today

    # 获取行情
    contract = Stock(ticker, 'SMART', 'USD')
    ib.qualifyContracts(contract)
    ib.reqMktData(contract, '', False, False)
    ticker_data = ib.ticker(contract)
    ib.sleep(1)

    current_price = ticker_data.ask if ticker_data.ask > 0 else ticker_data.last
    print(f"📊 {ticker} 监控中... 当前价: {current_price}")

    # 简单的买入策略示例
    if current_price > 0 and current_price < 300 and not has_traded_today:
        print("⚡ 触发买入！")
        # 这里放您的下单代码...
        # trade = ib.placeOrder(...)
        has_traded_today = True


def main_loop():
    global current_date, has_traded_today

    print("🚀 机器人已启动，正在持续监控中 (按 Ctrl+C 停止)...")

    while True:
        try:
            # 1. 检查连接
            if not connect_to_tws():
                continue

                # 2. 每日重置
            if datetime.date.today() != current_date:
                print("📅 日期变更，重置交易状态。")
                current_date = datetime.date.today()
                has_traded_today = False

            # 3. 检查时间并打印状态
            is_valid, reason = is_trading_session_valid()

            if is_valid:
                # --- 交易时间 ---
                execute_trade_logic('AAPL')
                # 交易时间检查频率高一点 (比如10秒)
                ib.sleep(10)
            else:
                # --- 休息时间 ---
                # 打印出来，让您看到它在动
                print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] 💤 待机中 ({reason}) - 等待开盘...")
                # 休息时间检查频率低一点 (比如5秒，为了演示方便)
                ib.sleep(5)

        except KeyboardInterrupt:
            print("\n🛑 程序已停止")
            break
        except Exception as e:
            print(f"❌ 出错: {e}")
            ib.sleep(5)


if __name__ == '__main__':
    main_loop()