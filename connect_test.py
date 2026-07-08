import asyncio
from ib_insync import *

# 1. 核心设置
util.startLoop()  # 开启事件循环（Jupyter或脚本环境必备）
ib = IB()


def connect_to_tws():
    print("🚀 正在尝试连接 TWS 模拟盘...")

    try:
        # 127.0.0.1 = 本机
        # 7497 = 模拟盘端口 (如果是实盘通常是 7496)
        # clientId = 1 (任意数字，只要不重复)
        ib.connect('127.0.0.1', 7497, clientId=1)
        print("✅ 连接成功！API 通道已打通。")
        return True
    except Exception as e:
        print(f"❌ 连接失败: {e}")
        print("💡 请检查：\n1. TWS 是否已打开并登录模拟盘？\n2. API端口是否设为 7497？\n3. clientId 是否被其他程序占用？")
        return False


if connect_to_tws():
    # --- 这里是连接成功后做的事 ---

    # 1. 获取账户摘要
    print("\n--- 💰 模拟账户资金概览 ---")
    # accountValues 返回很多数据，我们只抓取总资产(NetLiquidation)
    account_summary = ib.accountValues()
    for item in account_summary:
        if item.tag == 'NetLiquidation' and item.currency == 'USD':
            print(f"当前净资产: {item.value} USD")
            break

    # 2. 获取当前时间（测试数据读取）
    print(f"\n服务器当前时间: {ib.reqCurrentTime()}")

    # 3. 保持连接一小会儿，然后断开
    ib.sleep(2)
    ib.disconnect()
    print("\n👋 测试结束，已安全断开连接。")