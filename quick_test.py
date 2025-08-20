"""
快速测试脚本 - 用于快速验证 Aidge API 功能
"""

import os
import json
from dotenv import load_dotenv
from aidge_client import create_aidge_client

# 加载环境变量
load_dotenv()

def quick_test():
    """快速测试 Aidge API"""
    
    print("⚡ 快速测试 Aidge API")
    print("=" * 40)
    
    # 检查配置
    api_key = os.getenv('AIDGE_API_KEY')
    api_secret = os.getenv('AIDGE_API_SECRET')
    
    if not api_key or not api_secret:
        print("❌ 请先配置环境变量")
        return
    
    print("✅ 配置检查通过")
    
    # 创建客户端
    client = create_aidge_client()
    
    # 测试图片
    image_url = "https://cbu01.alicdn.com/img/ibank/O1CN01MdmKRc25QfowoNXlt_!!2218281487521-0-cib.jpg"
    
    # 只测试英文翻译
    test_request = [
        {
            "targetLanguage": "en",
            "sourceLanguage": "zh",
            "imageUrl": image_url,
            "includingProductArea": True,
            "useImageEditor": True,
            "translatingBrandInTheProduct": False
        }
    ]
    
    print(f"📋 测试请求:")
    print(json.dumps(test_request, indent=2, ensure_ascii=False))
    
    try:
        # 提交任务
        print(f"\n🚀 提交翻译任务...")
        result = client.submit_translation_task(test_request)
        
        if "error" in result:
            print(f"❌ 提交失败: {result['error']}")
            return
        
        print("✅ 任务提交成功")
        
        # 获取任务ID
        task_id = None
        if result.get("code") == "0" and result.get("body", {}).get("data", {}).get("result", {}).get("taskId"):
            task_id = result["body"]["data"]["result"]["taskId"]
        
        if not task_id:
            print("⚠️ 未获取到任务ID")
            return
        
        print(f"🎯 任务ID: {task_id}")
        
        # 快速等待结果（最多30秒）
        print(f"⏳ 等待结果（最多30秒）...")
        final_result = client.wait_for_result(task_id, max_wait_time=30, check_interval=3)
        
        if "error" in final_result:
            print(f"❌ 任务失败: {final_result['error']}")
        else:
            print("✅ 测试成功!")
            print("📝 API 功能正常")
            
    except Exception as e:
        print(f"❌ 测试异常: {str(e)}")


if __name__ == "__main__":
    quick_test() 