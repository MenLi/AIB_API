"""
Flask 应用测试脚本 - Aidge API
"""

import requests
import json
import time

# Flask 应用地址
BASE_URL = "http://localhost:5000"

def test_flask_app():
    """测试 Flask 应用"""
    
    print("🚀 开始测试 Flask Aidge API 应用...")
    
    # 测试1: 首页
    print("\n=== 测试1: 首页 ===")
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"状态码: {response.status_code}")
        print(f"响应: {response.json()}")
    except Exception as e:
        print(f"❌ 首页测试失败: {str(e)}")
    
    # 测试2: API 状态
    print("\n=== 测试2: API 状态 ===")
    try:
        response = requests.get(f"{BASE_URL}/api/aidge/status")
        print(f"状态码: {response.status_code}")
        print(f"响应: {response.json()}")
    except Exception as e:
        print(f"❌ API 状态测试失败: {str(e)}")
    
    # 测试3: 提交翻译任务
    print("\n=== 测试3: 提交翻译任务 ===")
    try:
        data = {
            "images": [
                {
                    "targetLanguage": "en",
                    "sourceLanguage": "zh",
                    "imageUrl": "https://cbu01.alicdn.com/img/ibank/O1CN01MdmKRc25QfowoNXlt_!!2218281487521-0-cib.jpg",
                    "includingProductArea": False,
                    "useImageEditor": False,
                    "translatingBrandInTheProduct": False
                }
            ]
        }
        response = requests.post(
            f"{BASE_URL}/api/aidge/submit",
            json=data,
            headers={"Content-Type": "application/json"}
        )
        print(f"状态码: {response.status_code}")
        print(f"响应: {response.json()}")
        
        # 如果提交成功，获取任务ID用于后续测试
        if response.status_code == 201:
            response_data = response.json()
            task_id = response_data.get('data', {}).get('taskId')
            
            if task_id:
                print(f"\n📝 获取到任务ID: {task_id}")
                
                # 测试4: 查询任务结果
                print("\n=== 测试4: 查询任务结果 ===")
                try:
                    response = requests.get(f"{BASE_URL}/api/aidge/result?taskId={task_id}")
                    print(f"状态码: {response.status_code}")
                    print(f"响应: {response.json()}")
                except Exception as e:
                    print(f"❌ 查询任务结果测试失败: {str(e)}")
                
                # 测试5: 提交并等待结果
                print("\n=== 测试5: 提交并等待结果 ===")
                try:
                    wait_data = {
                        "images": [
                            {
                                "targetLanguage": "en",
                                "sourceLanguage": "zh",
                                "imageUrl": "https://cbu01.alicdn.com/img/ibank/O1CN01MdmKRc25QfowoNXlt_!!2218281487521-0-cib.jpg"
                            }
                        ],
                        "wait_for_result": True,
                        "max_wait_time": 60,
                        "check_interval": 5
                    }
                    response = requests.post(
                        f"{BASE_URL}/api/aidge/translate",
                        json=wait_data,
                        headers={"Content-Type": "application/json"}
                    )
                    print(f"状态码: {response.status_code}")
                    print(f"响应: {response.json()}")
                except Exception as e:
                    print(f"❌ 提交并等待结果测试失败: {str(e)}")
                    
    except Exception as e:
        print(f"❌ 提交翻译任务测试失败: {str(e)}")
    
    # 测试6: 批量图片翻译
    print("\n=== 测试6: 批量图片翻译 ===")
    try:
        batch_data = {
            "images": [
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
        }
        response = requests.post(
            f"{BASE_URL}/api/aidge/submit",
            json=batch_data,
            headers={"Content-Type": "application/json"}
        )
        print(f"状态码: {response.status_code}")
        print(f"响应: {response.json()}")
    except Exception as e:
        print(f"❌ 批量图片翻译测试失败: {str(e)}")
    
    # 测试7: 错误处理
    print("\n=== 测试7: 错误处理 ===")
    try:
        # 测试缺少必填字段
        invalid_data = {
            "images": [
                {
                    "targetLanguage": "en"
                    # 缺少 sourceLanguage 和 imageUrl
                }
            ]
        }
        response = requests.post(
            f"{BASE_URL}/api/aidge/submit",
            json=invalid_data,
            headers={"Content-Type": "application/json"}
        )
        print(f"状态码: {response.status_code}")
        print(f"响应: {response.json()}")
    except Exception as e:
        print(f"❌ 错误处理测试失败: {str(e)}")
    
    print("\n🎉 Flask Aidge API 应用测试完成!")


def test_api_endpoints():
    """测试 API 端点"""
    print("\n📋 API 端点测试:")
    
    endpoints = [
        ("GET", "/", "首页"),
        ("GET", "/api/aidge/status", "API 状态"),
        ("POST", "/api/aidge/submit", "提交翻译任务"),
        ("GET", "/api/aidge/result", "查询任务结果"),
        ("POST", "/api/aidge/translate", "提交并等待结果")
    ]
    
    for method, endpoint, description in endpoints:
        try:
            if method == "GET":
                response = requests.get(f"{BASE_URL}{endpoint}")
            else:
                response = requests.get(f"{BASE_URL}{endpoint}")
            
            status = "✅" if response.status_code < 400 else "❌"
            print(f"{status} {method} {endpoint} - {description}")
        except Exception as e:
            print(f"❌ {method} {endpoint} - {description} (错误: {str(e)})")


if __name__ == "__main__":
    test_api_endpoints()
    test_flask_app() 