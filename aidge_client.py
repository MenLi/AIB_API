"""
Aidge API 客户端
使用 IOP SDK 支持图片翻译 Pro 版异步接口
"""

import json
import time
from typing import Dict, List, Optional, Any
from config import AIDGE_CONFIG
from IOP import IopClient, IopRequest


class AidgeClient:
    """Aidge API 客户端"""
    
    def __init__(self):
        """初始化 Aidge 客户端"""
        self.base_url = AIDGE_CONFIG['base_url']
        self.api_key = AIDGE_CONFIG['api_key']
        self.api_secret = AIDGE_CONFIG['api_secret']
        
        # 初始化 IOP 客户端
        self.client = IopClient(self.base_url, self.api_key, self.api_secret)
    
    def submit_translation_task(self, images: List[Dict[str, Any]]) -> Dict:
        """
        提交图片翻译任务
        
        Args:
            images: 图片列表，每个图片包含以下字段：
                - targetLanguage: 目标语言代码 (如 "en")
                - sourceLanguage: 源语言代码 (如 "zh")
                - imageUrl: 图片URL
                - includingProductArea: 是否翻译图片主体上文字 (可选)
                - useImageEditor: 是否返回文字位置信息 (可选)
                - translatingBrandInTheProduct: 是否翻译品牌 (可选)
                
        Returns:
            包含 taskId 的响应数据
        """
        # 验证图片数据
        if not images:
            return {"error": "图片列表不能为空"}
        
        # 验证必填字段
        for i, image in enumerate(images):
            required_fields = ["targetLanguage", "sourceLanguage", "imageUrl"]
            for field in required_fields:
                if field not in image:
                    return {"error": f"第 {i+1} 张图片缺少必填字段: {field}"}
        
        try:
            # 创建请求
            request = IopRequest('/ai/image/translation_mllm/batch')
            
            # 设置协议
            request.set_protocol('GOP')
            
            # 添加试用头（如果需要）
            # request.add_header("x-iop-trial", "true")
            
            # 添加图片参数
            param_json = json.dumps(images, ensure_ascii=False)
            request.add_api_param('paramJson', param_json)
            
            # 执行请求
            response = self.client.execute(request)
            
            # 返回响应
            return {
                "type": response.type,
                "code": response.code,
                "message": response.message,
                "request_id": response.request_id,
                "body": response.body
            }
            
        except Exception as e:
            return {"error": f"请求失败: {str(e)}"}
    
    def get_task_result(self, task_id: str) -> Dict:
        """
        查询任务结果
        
        Args:
            task_id: 任务ID
            
        Returns:
            任务结果数据
        """
        if not task_id:
            return {"error": "任务ID不能为空"}
        
        try:
            # 创建请求
            request = IopRequest('/ai/image/translation_mllm/query_results')
            
            # 设置协议
            request.set_protocol('GOP')
            
            # 添加任务ID参数
            request.add_api_param('taskId', task_id)
            
            # 执行请求
            response = self.client.execute(request)
            
            # 返回响应
            return {
                "type": response.type,
                "code": response.code,
                "message": response.message,
                "request_id": response.request_id,
                "body": response.body
            }
            
        except Exception as e:
            return {"error": f"查询失败: {str(e)}"}
    
    def wait_for_result(self, task_id: str, max_wait_time: int = 300, 
                       check_interval: int = 5) -> Dict:
        """
        等待任务完成并获取结果
        
        Args:
            task_id: 任务ID
            max_wait_time: 最大等待时间（秒）
            check_interval: 检查间隔（秒）
            
        Returns:
            最终结果数据
        """
        start_time = time.time()
        
        while time.time() - start_time < max_wait_time:
            result = self.get_task_result(task_id)
            
            if "error" in result:
                return result
            
            # 检查任务状态（根据实际返回格式调整）
            if "body" in result:
                try:
                    body_data = result["body"]
                    if isinstance(body_data, dict):
                        # 检查单个任务状态
                        task_status = body_data.get("data", {}).get("taskStatus")
                        if task_status == "finished":
                            return result
                        elif task_status == "failed":
                            return {"error": "任务执行失败", "data": result}
                        
                        # 检查批量任务状态
                        task_result_list = body_data.get("data", {}).get("taskResultList", [])
                        if task_result_list:
                            all_finished = all(task.get("taskStatus") == "finished" for task in task_result_list)
                            if all_finished:
                                return result
                            elif any(task.get("taskStatus") == "failed" for task in task_result_list):
                                return {"error": "批量任务执行失败", "data": result}
                except:
                    pass
            
            print(f"任务 {task_id} 正在处理中，等待 {check_interval} 秒后重试...")
            time.sleep(check_interval)
        
        return {"error": f"任务 {task_id} 超时，最大等待时间 {max_wait_time} 秒"}


def create_aidge_client() -> AidgeClient:
    """
    创建 Aidge 客户端实例
    
    Returns:
        AidgeClient 实例
    """
    return AidgeClient() 