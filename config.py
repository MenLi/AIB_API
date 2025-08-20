"""
Aidge API 配置文件
"""

import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# Flask应用配置
FLASK_CONFIG = {
    'host': os.getenv('FLASK_HOST', '0.0.0.0'),
    'port': int(os.getenv('FLASK_PORT', 5000)),
    'debug': os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
}

# API配置
API_CONFIG = {
    'version': '1.0.0',
    'title': 'Aidge API',
    'description': 'Aidge 图片翻译 API 服务'
}

# Aidge API 配置
AIDGE_CONFIG = {
    'base_url': os.getenv('AIDGE_BASE_URL', 'https://cn-api.aidc-ai.com'),
    'api_key': os.getenv('AIDGE_API_KEY', '500086'),
    'api_secret': os.getenv('AIDGE_API_SECRET', '8AqVP68kOamaxC8wb9AWtKjNrCs8XMjj'),
} 