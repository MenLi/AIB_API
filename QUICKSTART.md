# 🚀 AIB API 快速启动指南 - Aidge 图片翻译

## 5分钟快速上手

### 1. 安装依赖
```bash
# 激活虚拟环境
source .venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 2. 配置环境变量
创建 `.env` 文件：
```env
AIDGE_API_KEY=500086
AIDGE_API_SECRET=8AqVP68kOamaxC8wb9AWtKjNrCs8XMjj
AIDGE_BASE_URL=https://cn-api.aidc-ai.com
```

### 3. 测试连接
```bash
# 运行演示脚本
python demo.py
```

### 4. 启动服务
```bash
# 启动 Flask API 服务
python app.py
```

## 快速测试

### 测试 API 客户端
```bash
python test_real_image.py
```

### 测试 Flask 应用
```bash
# 先启动服务
python app.py

# 在另一个终端测试
python test_flask_app.py
```

## API 使用示例

### Python 客户端
```python
from aidge_client import create_aidge_client

# 创建客户端
client = create_aidge_client()

# 提交翻译任务
images = [
    {
        "targetLanguage": "en",
        "sourceLanguage": "zh",
        "imageUrl": "https://cbu01.alicdn.com/img/ibank/O1CN01MdmKRc25QfowoNXlt_!!2218281487521-0-cib.jpg"
    }
]

result = client.submit_translation_task(images)
task_id = result.get('data', {}).get('taskId')

# 查询结果
if task_id:
    result_data = client.get_task_result(task_id)
    print(result_data)
```

### HTTP API
```bash
# 提交翻译任务
curl -X POST "http://localhost:5000/api/aidge/submit" \
  -H "Content-Type: application/json" \
  -d '{
    "images": [
      {
        "targetLanguage": "en",
        "sourceLanguage": "zh",
        "imageUrl": "https://cbu01.alicdn.com/img/ibank/O1CN01MdmKRc25QfowoNXlt_!!2218281487521-0-cib.jpg"
      }
    ]
  }'

# 查询任务结果
curl "http://localhost:5000/api/aidge/result?taskId=your_task_id"
```

## 常见问题

### Q: 如何获取 Aidge API 配置？
A: 使用提供的配置：
- API Key: `500086`
- API Secret: `8AqVP68kOamaxC8wb9AWtKjNrCs8XMjj`
- Base URL: `https://cn-api.aidc-ai.com`

### Q: 遇到网络错误怎么办？
A: 检查网络连接，确认 API Base URL 是否正确

### Q: 遇到认证错误怎么办？
A: 检查 API Key 和 Secret 是否正确配置

### Q: 任务一直处理中怎么办？
A: 这是正常的异步处理，可以：
1. 等待更长时间
2. 使用 `wait_for_result` 方法自动等待
3. 定期查询任务状态

### Q: 图片翻译失败怎么办？
A: 检查：
1. 图片 URL 是否可访问
2. 图片格式是否支持 (png, jpeg, jpg, bmp)
3. 图片大小是否超过限制 (10MB)
4. 图片尺寸是否超过限制 (4000x4000)

## 下一步

- 📖 查看 [README.md](README.md) 了解详细功能
- 🔧 查看 [SETUP.md](SETUP.md) 了解完整设置
- 🧪 运行 [demo.py](demo.py) 查看演示
- 🚀 启动 [app.py](app.py) 提供 API 服务

## 支持

如果遇到问题，请检查：
1. 环境变量配置是否正确
2. 网络连接是否正常
3. 图片 URL 是否可访问
4. API 参数是否正确

参考文档：
- [Aidge API 文档](https://aidge.yuque.com/org-wiki-aidge-bzb63a/brbggt/skwawz0dmll1t5z8) 