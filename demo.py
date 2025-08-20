"""
Aidge API 演示脚本
"""

import os
import json
import time
from dotenv import load_dotenv
from aidge_client import create_aidge_client

# 加载环境变量
load_dotenv()

def demo_aidge_api():
    """演示 Aidge API 使用方法"""
    
    print("🎯 Aidge 图片翻译 API 演示")
    print("=" * 50)
    
    # 检查配置
    api_key = os.getenv('AIDGE_API_KEY')
    api_secret = os.getenv('AIDGE_API_SECRET')
    
    if not api_key or not api_secret:
        print("❌ 请先配置环境变量:")
        print("   AIDGE_API_KEY=500086")
        print("   AIDGE_API_SECRET=8AqVP68kOamaxC8wb9AWtKjNrCs8XMjj")
        print("\n📖 详细配置说明请查看 SETUP.md")
        return
    
    print("✅ 配置检查通过")
    
    # 创建客户端
    client = create_aidge_client()
    
    # 演示图片数据
    demo_images = [
        {
            "targetLanguage": "en",
            "sourceLanguage": "zh",
            "imageUrl": "https://cbu01.alicdn.com/img/ibank/O1CN01MdmKRc25QfowoNXlt_!!2218281487521-0-cib.jpg",
            "includingProductArea": False,
            "useImageEditor": False,
            "translatingBrandInTheProduct": False
        },
        {
            "targetLanguage": "en", 
            "sourceLanguage": "zh",
            "imageUrl": "https://img.alicdn.com/imgextra/i1/1955749012/O1CN016P3Jas2GRY7vaevsK_!!1955749012.jpg",
            "includingProductArea": True,
            "useImageEditor": True,
            "translatingBrandInTheProduct": False
        }
    ]
    
    print(f"\n📋 演示图片数据:")
    print(json.dumps(demo_images, indent=2, ensure_ascii=False))
    
    # 演示1: 提交翻译任务
    print("\n" + "="*30)
    print("演示1: 提交翻译任务")
    print("="*30)
    
    try:
        result = client.submit_translation_task(demo_images)
        if "error" in result:
            print(f"❌ 错误: {result['error']}")
            print("💡 提示: 请检查网络连接和API配置")
        else:
            print("✅ 任务提交成功")
            print(f"📝 响应数据: {json.dumps(result, indent=2, ensure_ascii=False)}")
            
            # 获取任务ID
            task_id = result.get('body', {}).get('data', {}).get('result', {}).get('taskId')
            if task_id:
                print(f"🎯 任务ID: {task_id}")
                
                # 演示2: 查询任务结果
                print("\n" + "="*30)
                print("演示2: 查询任务结果")
                print("="*30)
                
                # 等待一段时间再查询
                print("⏳ 等待 10 秒后查询结果...")
                time.sleep(10)
                
                result_data = client.get_task_result(task_id)
                if "error" in result_data:
                    print(f"❌ 查询结果失败: {result_data['error']}")
                else:
                    print("✅ 查询结果成功")
                    print(f"📝 结果数据: {json.dumps(result_data, indent=2, ensure_ascii=False)}")
                
                # 演示3: 等待任务完成
                print("\n" + "="*30)
                print("演示3: 等待任务完成（最多等待 120 秒）")
                print("="*30)
                
                final_result = client.wait_for_result(task_id, max_wait_time=60, check_interval=5)
                if "error" in final_result:
                    print(f"❌ 等待结果失败: {final_result['error']}")
                else:
                    print("✅ 任务完成")
                    print(f"📝 最终结果: {json.dumps(final_result, indent=2, ensure_ascii=False)}")
                    
            else:
                print("⚠️ 未获取到任务ID")
                
    except Exception as e:
        print(f"❌ 演示异常: {str(e)}")
    
    # 演示4: 单张图片翻译
    print("\n" + "="*30)
    print("演示4: 单张图片翻译")
    print("="*30)
    
    try:
        single_image = [
            {
                "targetLanguage": "en",
                "sourceLanguage": "zh",
                "imageUrl": "https://cbu01.alicdn.com/img/ibank/O1CN01MdmKRc25QfowoNXlt_!!2218281487521-0-cib.jpg",
                "includingProductArea": False,
                "useImageEditor": False,
                "translatingBrandInTheProduct": False
            }
        ]
        
        result = client.submit_translation_task(single_image)
        if "error" in result:
            print(f"❌ 单张图片翻译失败: {result['error']}")
        else:
            print("✅ 单张图片翻译任务提交成功")
            print(f"📝 任务ID: {result.get('body', {}).get('data', {}).get('result', {}).get('taskId', 'N/A')}")
            
    except Exception as e:
        print(f"❌ 单张图片翻译异常: {str(e)}")
    
    # 演示5: 不同语言翻译
    print("\n" + "="*30)
    print("演示5: 不同语言翻译")
    print("="*30)
    
    try:
        multi_language_images = [
            {
                "targetLanguage": "en",
                "sourceLanguage": "zh",
                "imageUrl": "https://cbu01.alicdn.com/img/ibank/O1CN01MdmKRc25QfowoNXlt_!!2218281487521-0-cib.jpg"
            },
            {
                "targetLanguage": "ja",
                "sourceLanguage": "zh", 
                "imageUrl": "https://cbu01.alicdn.com/img/ibank/O1CN01MdmKRc25QfowoNXlt_!!2218281487521-0-cib.jpg"
            },
            {
                "targetLanguage": "ko",
                "sourceLanguage": "zh",
                "imageUrl": "https://cbu01.alicdn.com/img/ibank/O1CN01MdmKRc25QfowoNXlt_!!2218281487521-0-cib.jpg"
            }
        ]
        
        result = client.submit_translation_task(multi_language_images)
        if "error" in result:
            print(f"❌ 多语言翻译失败: {result['error']}")
        else:
            print("✅ 多语言翻译任务提交成功")
            print(f"📝 任务ID: {result.get('body', {}).get('data', {}).get('result', {}).get('taskId', 'N/A')}")
            
    except Exception as e:
        print(f"❌ 多语言翻译异常: {str(e)}")
    
    print("\n" + "="*50)
    print("🎉 Aidge API 演示完成!")
    print("="*50)
    print("\n📚 更多信息请查看:")
    print("  - README.md: 项目说明")
    print("  - SETUP.md: 设置指南")
    print("  - test_real_image.py: 真实图片测试")
    print("  - app.py: Flask API 服务")


if __name__ == "__main__":
    demo_aidge_api() 