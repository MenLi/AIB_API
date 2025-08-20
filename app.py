"""
Flask 应用 - AIB API 服务
支持 Aidge 图片翻译 API
"""

from flask import Flask, request, jsonify, render_template
from aidge_client import create_aidge_client
from config import FLASK_CONFIG, API_CONFIG
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

app = Flask(__name__)

# 创建 Aidge 客户端
aidge_client = create_aidge_client()


@app.route('/')
def index():
    """Web 界面首页"""
    return render_template('index.html')

@app.route('/api')
def api_info():
    """API 信息页面"""
    return jsonify({
        "message": "AIB API 服务",
        "version": API_CONFIG['version'],
        "description": API_CONFIG['description'],
        "services": {
            "aidge": {
                "description": "Aidge 图片翻译 Pro 版 API",
                "endpoints": [
                    "POST /api/aidge/submit - 提交翻译任务",
                    "GET /api/aidge/result - 查询任务结果",
                    "POST /api/aidge/translate - 提交并等待结果"
                ]
            }
        }
    })


@app.route('/api/aidge/submit', methods=['POST'])
def submit_translation_task():
    """
    提交图片翻译任务
    
    请求体示例:
    {
        "images": [
            {
                "targetLanguage": "en",
                "sourceLanguage": "zh", 
                "imageUrl": "https://cbu01.alicdn.com/img/ibank/O1CN01MdmKRc25QfowoNXlt_!!2218281487521-0-cib.jpg",
                "includingProductArea": false,
                "useImageEditor": false,
                "translatingBrandInTheProduct": false
            }
        ]
    }
    """
    try:
        data = request.get_json()
        if not data or 'images' not in data:
            return jsonify({"error": "请求体必须包含 images 字段"}), 400
        
        images = data['images']
        if not isinstance(images, list) or len(images) == 0:
            return jsonify({"error": "images 必须是非空数组"}), 400
        
        result = aidge_client.submit_translation_task(images)
        
        if "error" in result:
            return jsonify(result), 400
        else:
            return jsonify(result), 201
            
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/aidge/result', methods=['GET'])
def get_translation_result():
    """
    查询翻译任务结果
    
    查询参数:
    - taskId: 任务ID (必填)
    """
    try:
        task_id = request.args.get('taskId')
        if not task_id:
            return jsonify({"error": "缺少必填参数 taskId"}), 400
        
        result = aidge_client.get_task_result(task_id)
        
        if "error" in result:
            return jsonify(result), 400
        else:
            return jsonify(result)
            
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/aidge/translate', methods=['POST'])
def translate_and_wait():
    """
    提交翻译任务并等待结果
    
    请求体示例:
    {
        "images": [
            {
                "targetLanguage": "en",
                "sourceLanguage": "zh",
                "imageUrl": "https://cbu01.alicdn.com/img/ibank/O1CN01MdmKRc25QfowoNXlt_!!2218281487521-0-cib.jpg"
            }
        ],
        "wait_for_result": true,
        "max_wait_time": 300,
        "check_interval": 5
    }
    """
    try:
        data = request.get_json()
        if not data or 'images' not in data:
            return jsonify({"error": "请求体必须包含 images 字段"}), 400
        
        images = data['images']
        wait_for_result = data.get('wait_for_result', False)
        max_wait_time = data.get('max_wait_time', 300)
        check_interval = data.get('check_interval', 5)
        
        # 提交任务
        submit_result = aidge_client.submit_translation_task(images)
        
        if "error" in submit_result:
            return jsonify(submit_result), 400
        
        # 如果不等待结果，直接返回任务ID
        if not wait_for_result:
            return jsonify(submit_result), 201
        
        # 等待结果
        task_id = submit_result.get('data', {}).get('taskId')
        if not task_id:
            return jsonify({"error": "未获取到任务ID"}), 500
        
        # 等待任务完成
        final_result = aidge_client.wait_for_result(
            task_id, 
            max_wait_time=max_wait_time,
            check_interval=check_interval
        )
        
        if "error" in final_result:
            return jsonify(final_result), 400
        else:
            return jsonify(final_result)
            
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/aidge/status', methods=['GET'])
def get_api_status():
    """获取 API 状态"""
    return jsonify({
        "status": "running",
        "service": "Aidge Image Translation API",
        "base_url": aidge_client.base_url,
        "api_key_configured": bool(aidge_client.api_key),
        "api_secret_configured": bool(aidge_client.api_secret)
    })


@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "接口不存在"}), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "服务器内部错误"}), 500


if __name__ == '__main__':
    app.run(
        host=FLASK_CONFIG['host'],
        port=FLASK_CONFIG['port'],
        debug=FLASK_CONFIG['debug']
    ) 