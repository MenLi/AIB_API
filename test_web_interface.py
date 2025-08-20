#!/usr/bin/env python3
"""
Web界面图片显示功能测试脚本
"""

import requests
import json
import time
from config import AIDGE_CONFIG

def test_web_interface():
    """测试Web界面功能"""
    
    print("🌐 Web界面图片显示功能测试")
    print("=" * 50)
    
    # 测试图片URL
    test_images = [
        "https://cbu01.alicdn.com/img/ibank/O1CN01MdmKRc25QfowoNXlt_!!2218281487521-0-cib.jpg",
        "https://img.alicdn.com/imgextra/i1/1955749012/O1CN016P3Jas2GRY7vaevsK_!!1955749012.jpg"
    ]
    
    # 构建请求数据
    request_data = {
        "images": [
            {
                "targetLanguage": "en",
                "sourceLanguage": "zh",
                "imageUrl": test_images[0],
                "includingProductArea": True,
                "useImageEditor": True,
                "translatingBrandInTheProduct": False
            },
            {
                "targetLanguage": "fr",
                "sourceLanguage": "zh", 
                "imageUrl": test_images[1],
                "includingProductArea": True,
                "useImageEditor": True,
                "translatingBrandInTheProduct": False
            }
        ]
    }
    
    print("📋 测试请求数据:")
    print(json.dumps(request_data, indent=2, ensure_ascii=False))
    
    try:
        # 1. 测试Web界面首页
        print(f"\n1️⃣ 测试Web界面首页...")
        response = requests.get("http://localhost:5000/")
        if response.status_code == 200:
            print("✅ Web界面首页访问成功")
        else:
            print(f"❌ Web界面首页访问失败: {response.status_code}")
            return
        
        # 2. 测试API状态
        print(f"\n2️⃣ 测试API状态...")
        response = requests.get("http://localhost:5000/api/aidge/status")
        if response.status_code == 200:
            status_data = response.json()
            print(f"✅ API状态正常: {status_data.get('status')}")
        else:
            print(f"❌ API状态检查失败: {response.status_code}")
            return
        
        # 3. 提交翻译任务
        print(f"\n3️⃣ 提交翻译任务...")
        response = requests.post(
            "http://localhost:5000/api/aidge/submit",
            json=request_data,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 201:
            result = response.json()
            print("✅ 翻译任务提交成功")
            
            # 获取任务ID
            task_id = None
            if result.get("code") == "0" and result.get("body", {}).get("data", {}).get("result", {}).get("taskId"):
                task_id = result["body"]["data"]["result"]["taskId"]
                print(f"🎯 任务ID: {task_id}")
                
                # 4. 等待并查询结果
                print(f"\n4️⃣ 等待翻译完成...")
                max_attempts = 30
                for attempt in range(max_attempts):
                    response = requests.get(f"http://localhost:5000/api/aidge/result?taskId={task_id}")
                    
                    if response.status_code == 200:
                        result = response.json()
                        
                        if result.get("code") == "0":
                            task_status = result.get("body", {}).get("data", {}).get("taskStatus")
                            
                            if task_status == "finished":
                                print("✅ 翻译任务完成!")
                                
                                # 5. 分析结果中的图片信息
                                print(f"\n5️⃣ 分析翻译结果...")
                                task_result_list = result.get("body", {}).get("data", {}).get("taskResultList", [])
                                
                                for i, task_result in enumerate(task_result_list):
                                    print(f"\n📷 图片 {i+1} 结果分析:")
                                    
                                    if task_result.get("taskStatus") == "finished":
                                        struct_data = task_result.get("structData", {})
                                        
                                        # 检查是否有翻译后的图片URL
                                        if struct_data.get("message") and struct_data["message"][0].get("edit_info"):
                                            edit_info = struct_data["message"][0]["edit_info"]
                                            
                                            if edit_info.get("imageUrl"):
                                                print(f"🎨 翻译后图片URL: {edit_info['imageUrl']}")
                                            else:
                                                print("⚠️ 未找到翻译后图片URL")
                                            
                                            # 显示文字翻译
                                            text_areas = edit_info.get("textAreas", [])
                                            if text_areas:
                                                print(f"📝 翻译了 {len(text_areas)} 个文字区域:")
                                                for j, text_area in enumerate(text_areas):
                                                    original = text_area.get("content", "")
                                                    translated = ""
                                                    if text_area.get("texts") and text_area["texts"]:
                                                        translated = text_area["texts"][0].get("value", "")
                                                    print(f"  {j+1}. {original} → {translated}")
                                            else:
                                                print("⚠️ 未找到文字翻译结果")
                                        else:
                                            print("⚠️ 未找到翻译数据结构")
                                    else:
                                        print(f"❌ 图片 {i+1} 翻译失败")
                                
                                print(f"\n🎉 Web界面图片显示功能测试完成!")
                                print(f"💡 现在可以在浏览器中访问 http://localhost:5000 查看完整的图片对比效果")
                                return
                                
                            elif task_status == "failed":
                                print("❌ 翻译任务失败")
                                return
                            else:
                                print(f"⏳ 任务进行中... ({attempt + 1}/{max_attempts})")
                        else:
                            print(f"❌ 查询结果失败: {result.get('message', '未知错误')}")
                            return
                    else:
                        print(f"❌ 查询结果请求失败: {response.status_code}")
                        return
                    
                    time.sleep(10)  # 等待10秒
                
                print("⏰ 任务超时")
                
            else:
                print("⚠️ 未获取到任务ID")
        else:
            print(f"❌ 提交任务失败: {response.status_code}")
            print(f"错误信息: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ 无法连接到Web服务，请确保Flask服务正在运行")
        print("💡 运行命令: python app.py")
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {str(e)}")

if __name__ == "__main__":
    test_web_interface() 