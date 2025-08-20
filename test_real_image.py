"""
使用真实图片测试 Aidge API
"""

import os
import json
import time
from dotenv import load_dotenv
from aidge_client import create_aidge_client

# 加载环境变量
load_dotenv()

def test_real_image():
    """使用真实图片测试 Aidge API"""
    
    print("🎯 使用真实图片测试 Aidge API")
    print("=" * 50)
    
    # 检查配置
    api_key = os.getenv('AIDGE_API_KEY')
    api_secret = os.getenv('AIDGE_API_SECRET')
    
    if not api_key or not api_secret:
        print("❌ 请先配置环境变量:")
        print("   AIDGE_API_KEY=500086")
        print("   AIDGE_API_SECRET=8AqVP68kOamaxC8wb9AWtKjNrCs8XMjj")
        return
    
    print("✅ 配置检查通过")
    
    # 创建客户端
    client = create_aidge_client()
    
    # 真实图片地址
    image_url = "https://cbu01.alicdn.com/img/ibank/O1CN01MdmKRc25QfowoNXlt_!!2218281487521-0-cib.jpg"
    
    print(f"📷 测试图片地址: {image_url}")
    
    # 测试不同语言翻译 - 只测试英文，减少测试时间
    languages = [
        {"code": "en", "name": "英文"}
    ]
    
    for lang in languages:
        print(f"\n" + "="*40)
        print(f"测试翻译为 {lang['name']} ({lang['code']})")
        print("="*40)
        
        # 构建翻译请求
        translation_request = [
            {
                "targetLanguage": lang['code'],
                "sourceLanguage": "zh",
                "imageUrl": image_url,
                "includingProductArea": True,
                "useImageEditor": True,
                "translatingBrandInTheProduct": False
            }
        ]
        
        print(f"📋 翻译请求参数:")
        print(json.dumps(translation_request, indent=2, ensure_ascii=False))
        
        try:
            # 提交翻译任务
            print(f"\n🚀 提交翻译任务...")
            result = client.submit_translation_task(translation_request)
            
            if "error" in result:
                print(f"❌ 提交任务失败: {result['error']}")
                continue
            
            print(f"✅ 任务提交成功")
            print(f"📝 响应数据: {json.dumps(result, indent=2, ensure_ascii=False)}")
            
            # 获取任务ID
            task_id = None
            if result.get("code") == "0" and result.get("body", {}).get("data", {}).get("result", {}).get("taskId"):
                task_id = result["body"]["data"]["result"]["taskId"]
            
            if not task_id:
                print("⚠️ 未获取到任务ID")
                continue
            
            print(f"🎯 任务ID: {task_id}")
            
            # 等待并查询结果 - 缩短等待时间
            print(f"⏳ 等待任务完成...")
            final_result = client.wait_for_result(task_id, max_wait_time=60, check_interval=5)
            
            if "error" in final_result:
                print(f"❌ 任务执行失败: {final_result['error']}")
            else:
                print(f"✅ 翻译完成!")
                print(f"📝 最终结果: {json.dumps(final_result, indent=2, ensure_ascii=False)}")
                
        except Exception as e:
            print(f"❌ 测试异常: {str(e)}")
    
    print(f"\n" + "="*50)
    print("🎉 真实图片测试完成!")
    print("="*50)


def test_batch_translation():
    """批量翻译测试"""
    print(f"\n🔄 批量翻译测试")
    print("=" * 50)
    
    client = create_aidge_client()
    
    # 真实图片地址
    image_url = "https://cbu01.alicdn.com/img/ibank/O1CN01MdmKRc25QfowoNXlt_!!2218281487521-0-cib.jpg"
    
    # 批量翻译 - 只测试英文和法文，减少测试时间
    batch_request = [
        {
            "targetLanguage": "en",
            "sourceLanguage": "zh",
            "imageUrl": image_url,
            "includingProductArea": True,
            "useImageEditor": True,
            "translatingBrandInTheProduct": False
        },
        {
            "targetLanguage": "fr",
            "sourceLanguage": "zh",
            "imageUrl": image_url,
            "includingProductArea": True,
            "useImageEditor": True,
            "translatingBrandInTheProduct": False
        }
    ]
    
    print(f"📋 批量翻译请求:")
    print(json.dumps(batch_request, indent=2, ensure_ascii=False))
    
    try:
        print(f"\n🚀 提交批量翻译任务...")
        result = client.submit_translation_task(batch_request)
        
        if "error" in result:
            print(f"❌ 批量翻译失败: {result['error']}")
            return
        
        print(f"✅ 批量翻译任务提交成功")
        print(f"📝 响应数据: {json.dumps(result, indent=2, ensure_ascii=False)}")
        
        # 获取任务ID
        task_id = None
        if result.get("code") == "0" and result.get("body", {}).get("data", {}).get("result", {}).get("taskId"):
            task_id = result["body"]["data"]["result"]["taskId"]
        
        if task_id:
            print(f"🎯 任务ID: {task_id}")
            
            # 等待并查询结果 - 缩短等待时间
            print(f"⏳ 等待批量翻译完成...")
            final_result = client.wait_for_result(task_id, max_wait_time=120, check_interval=10)
            
            if "error" in final_result:
                print(f"❌ 批量翻译失败: {final_result['error']}")
            else:
                print(f"✅ 批量翻译完成!")
                print(f"📝 最终结果: {json.dumps(final_result, indent=2, ensure_ascii=False)}")
        else:
            print("⚠️ 未获取到任务ID")
        
    except Exception as e:
        print(f"❌ 批量翻译异常: {str(e)}")


def test_multiple_images():
    """多张图片批量翻译测试"""
    print(f"\n🖼️ 多张图片批量翻译测试")
    print("=" * 50)
    
    client = create_aidge_client()
    
    # 多张真实图片地址
    image_urls = [
        "https://cbu01.alicdn.com/img/ibank/O1CN01MdmKRc25QfowoNXlt_!!2218281487521-0-cib.jpg",
        "https://img.alicdn.com/imgextra/i1/1955749012/O1CN016P3Jas2GRY7vaevsK_!!1955749012.jpg",
        "https://cbu01.alicdn.com/img/ibank/O1CN01i2QLwu1zO1riOllDn_!!2207617286703-0-cib.jpg"
    ]
    
    # 构建多张图片的批量翻译请求（都翻译为英文）
    batch_request = []
    for i, image_url in enumerate(image_urls, 1):
        batch_request.append({
            "targetLanguage": "en",
            "sourceLanguage": "zh",
            "imageUrl": image_url,
            "includingProductArea": True,
            "useImageEditor": True,
            "translatingBrandInTheProduct": False
        })
        print(f"📷 图片 {i}: {image_url}")
    
    print(f"\n📋 多张图片批量翻译请求:")
    print(json.dumps(batch_request, indent=2, ensure_ascii=False))
    
    try:
        print(f"\n🚀 提交多张图片批量翻译任务...")
        result = client.submit_translation_task(batch_request)
        
        if "error" in result:
            print(f"❌ 多张图片批量翻译失败: {result['error']}")
            return
        
        print(f"✅ 多张图片批量翻译任务提交成功")
        print(f"📝 响应数据: {json.dumps(result, indent=2, ensure_ascii=False)}")
        
        # 获取任务ID
        task_id = None
        if result.get("code") == "0" and result.get("body", {}).get("data", {}).get("result", {}).get("taskId"):
            task_id = result["body"]["data"]["result"]["taskId"]
        
        if task_id:
            print(f"🎯 任务ID: {task_id}")
            
            # 等待并查询结果
            print(f"⏳ 等待多张图片批量翻译完成...")
            final_result = client.wait_for_result(task_id, max_wait_time=180, check_interval=10)
            
            if "error" in final_result:
                print(f"❌ 多张图片批量翻译失败: {final_result['error']}")
            else:
                print(f"✅ 多张图片批量翻译完成!")
                print(f"📝 最终结果: {json.dumps(final_result, indent=2, ensure_ascii=False)}")
                
                # 解析并显示每张图片的翻译结果
                print(f"\n🎯 翻译结果总结:")
                if "body" in final_result and "data" in final_result["body"]:
                    task_result_list = final_result["body"]["data"].get("taskResultList", [])
                    for i, task_result in enumerate(task_result_list, 1):
                        print(f"\n📷 图片 {i} 翻译结果:")
                        if "structData" in task_result:
                            struct_data = task_result["structData"]
                            if "message" in struct_data:
                                for message in struct_data["message"]:
                                    if "edit_info" in message:
                                        edit_info = message["edit_info"]
                                        if "textAreas" in edit_info:
                                            for text_area in edit_info["textAreas"]:
                                                original = text_area.get("content", "")
                                                translated = ""
                                                if "texts" in text_area and text_area["texts"]:
                                                    translated = text_area["texts"][0].get("value", "")
                                                
                                                if original and translated:
                                                    print(f"  📝 {original} → {translated}")
        else:
            print("⚠️ 未获取到任务ID")
        
    except Exception as e:
        print(f"❌ 多张图片批量翻译异常: {str(e)}")


if __name__ == "__main__":
    test_real_image()
    test_batch_translation()
    test_multiple_images() 