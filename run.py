#!/usr/bin/env python3
"""
启动脚本
"""

import os
from dotenv import load_dotenv
from app import app

# 加载环境变量
load_dotenv()

def check_environment():
    """检查环境变量配置"""
    print("🔍 检查环境变量配置...")
    
    # 检查 Aidge API 配置
    api_key = os.getenv('AIDGE_API_KEY')
    api_secret = os.getenv('AIDGE_API_SECRET')
    base_url = os.getenv('AIDGE_BASE_URL')
    
    if not api_key:
        print("❌ 错误: 未设置 AIDGE_API_KEY 环境变量")
        print("请在 .env 文件中添加: AIDGE_API_KEY=500086")
        return False
    
    if not api_secret:
        print("❌ 错误: 未设置 AIDGE_API_SECRET 环境变量")
        print("请在 .env 文件中添加: AIDGE_API_SECRET=8AqVP68kOamaxC8wb9AWtKjNrCs8XMjj")
        return False
    
    if not base_url:
        print("❌ 错误: 未设置 AIDGE_BASE_URL 环境变量")
        print("请在 .env 文件中添加: AIDGE_BASE_URL=https://cn-api.aidc-ai.com")
        return False
    
    print("✅ 环境变量配置正确")
    return True

def main():
    """主函数"""
    print("🚀 启动 Aidge API 服务")
    print("=" * 50)
    
    # 检查环境变量
    if not check_environment():
        print("\n❌ 环境变量配置错误，请检查 .env 文件")
        return
    
    # 获取配置
    host = os.getenv('FLASK_HOST', '0.0.0.0')
    port = int(os.getenv('FLASK_PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    print(f"🌐 服务地址: http://{host}:{port}")
    print(f"🔧 调试模式: {debug}")
    print("=" * 50)
    
    # 启动应用
    app.run(host=host, port=port, debug=debug)

if __name__ == "__main__":
    main() 