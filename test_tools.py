#!/usr/bin/env python3
"""
Simple test to verify tool execution works correctly.
"""

import asyncio
import json
from src.tools import get_available_tools

async def test_tools():
    """Test that tools execute properly."""
    tools = get_available_tools()
    
    print("🔧 Testing Tool Execution")
    print(f"Available tools: {list(tools.keys())}")
    
    # Test traffic tool
    traffic_tool = tools.get("check_traffic")
    if traffic_tool:
        print("\n📍 Testing traffic tool...")
        result = await traffic_tool.safe_execute(
            origin="Restaurant A", 
            destination="Customer B"
        )
        print(f"Traffic tool result: {result.success}")
        print(f"Traffic data keys: {list(result.data.keys())}")
    
    # Test merchant tool
    merchant_tool = tools.get("get_merchant_status")
    if merchant_tool:
        print("\n🏪 Testing merchant tool...")
        result = await merchant_tool.safe_execute(merchant_id="MERCHANT_001")
        print(f"Merchant tool result: {result.success}")
        print(f"Merchant data keys: {list(result.data.keys())}")
    
    # Test customer notification tool
    notify_tool = tools.get("notify_customer")
    if notify_tool:
        print("\n📱 Testing notification tool...")
        result = await notify_tool.safe_execute(
            customer_id="CUSTOMER_001",
            message_type="delay_notification"
        )
        print(f"Notification tool result: {result.success}")
        print(f"Notification data keys: {list(result.data.keys())}")

if __name__ == "__main__":
    asyncio.run(test_tools())
