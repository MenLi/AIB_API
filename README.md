# Aidge API 集成项目

这是一个完整的 Aidge API 集成项目，支持图片翻译功能。项目使用 Flask 框架提供 RESTful API 服务，并集成了 Aidge 的图片翻译 Pro 版异步接口。

## 🚀 功能特性

- **图片翻译**: 支持将图片中的文字从中文翻译为多种语言（英文、法文、泰文等）
- **异步处理**: 支持异步任务提交和结果查询
- **批量翻译**: 支持一次性提交多个翻译任务
- **RESTful API**: 提供完整的 REST API 接口
- **错误处理**: 完善的错误处理和重试机制
- **状态监控**: 实时监控任务状态和进度

## 📋 翻译结果示例

### 英文翻译
- F1方程式 → F1 Formula
- 遥控车 → Remote Control Car  
- 尾部可发射喷雾 → Tail Spray Function
- 灯光喷雾·远距离遥控 → Light and Spray · Long-Range Control

### 法文翻译
- F1方程式 → Formule 1
- 遥控车 → Voiture télécommandée
- 尾部可发射喷雾 → Éjection de brume à l'arrière
- 灯光喷雾·远距离遥控 → Lumières et brume · Télécommande longue distance

### 泰文翻译
- F1方程式 → F1 ฟอร์มูล่า
- 遥控车 → รถบังคับ
- 尾部可发射喷雾 → ส่งสเปรย์จากท้ายรถ
- 灯光喷雾·远距离遥控 → ไฟสเปรย์ · ควบคุมระยะไกล

## 🛠️ 技术栈

- **Python 3.9+**
- **Flask 2.3.3** - Web 框架
- **requests 2.31.0** - HTTP 客户端
- **python-dotenv 1.0.0** - 环境变量管理
- **IOP SDK** - Aidge API 客户端

## 📦 安装和配置

### 1. 克隆项目
```bash
git clone <repository-url>
cd AIB_API
```

### 2. 创建虚拟环境
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# 或
.venv\Scripts\activate  # Windows
```

### 3. 安装依赖
```bash
pip install -r requirements.txt
```

### 4. 配置环境变量
创建 `.env` 文件：
```env
AIDGE_API_KEY=500086
AIDGE_API_SECRET=8AqVP68kOamaxC8wb9AWtKjNrCs8XMjj
AIDGE_BASE_URL=https://cn-api.aidc-ai.com
```

## 🚀 快速开始

### 启动 Flask 服务
```bash
python run.py
```

服务将在 `http://localhost:5000` 启动

### API 端点

#### 1. 提交翻译任务
```http
POST /api/aidge/submit
Content-Type: application/json

{
  "images": [
    {
      "targetLanguage": "en",
      "sourceLanguage": "zh", 
      "imageUrl": "https://cbu01.alicdn.com/img/ibank/O1CN01MdmKRc25QfowoNXlt_!!2218281487521-0-cib.jpg",
      "includingProductArea": true,
      "useImageEditor": true,
      "translatingBrandInTheProduct": false
    }
  ]
}
```

#### 2. 查询任务结果
```http
GET /api/aidge/result?task_id=<task_id>
```

#### 3. 提交并等待结果
```http
POST /api/aidge/translate
Content-Type: application/json

{
  "images": [...],
  "wait_timeout": 300
}
```

## 📝 使用示例

### Python 客户端使用

```python
from aidge_client import create_aidge_client

# 创建客户端
client = create_aidge_client()

# 提交翻译任务
images = [{
    "targetLanguage": "en",
    "sourceLanguage": "zh",
      "imageUrl": "https://cbu01.alicdn.com/img/ibank/O1CN01MdmKRc25QfowoNXlt_!!2218281487521-0-cib.jpg",
    "includingProductArea": True,
    "useImageEditor": True,
    "translatingBrandInTheProduct": False
}]

result = client.submit_translation_task(images)
task_id = result["body"]["data"]["result"]["taskId"]

# 查询结果
final_result = client.wait_for_result(task_id)
```

### 测试脚本

运行测试脚本：
```bash
python quick_test.py        # 快速测试（30秒）
python test_real_image.py   # 完整测试（60秒）
python demo.py              # 演示脚本
```

## 🔧 项目结构

```
AIB_API/
├── aidge_client.py      # Aidge API 客户端
├── app.py              # Flask 应用
├── config.py           # 配置文件
├── IOP.py              # IOP SDK
├── requirements.txt    # 依赖项
├── run.py             # 启动脚本
├── test_real_image.py # 真实图片测试
├── demo.py            # 演示脚本
├── .env               # 环境变量
└── README.md          # 项目文档
```

## 🧪 测试

### 单元测试
```bash
python -m pytest tests/
```

### 集成测试
```bash
python test_real_image.py
python quick_test.py
```

## 📊 API 响应格式

### 任务提交响应
```json
{
  "type": null,
  "code": "0",
  "message": null,
  "request_id": "xxx",
  "body": {
    "data": {
      "usage": 0,
      "result": {
        "taskId": "xxx-xxx-xxx"
      }
    },
    "resCode": 200,
    "resMessage": "success"
  }
}
```

### 任务结果响应
```json
{
  "type": null,
  "code": "0",
  "body": {
    "data": {
      "taskStatus": "finished",
      "taskResultList": [
        {
          "structData": {
            "message": [
              {
                "edit_info": {
                  "textAreas": [
                    {
                      "content": "原文",
                      "texts": [
                        {
                          "value": "译文",
                          "language": "en"
                        }
                      ]
                    }
                  ]
                }
              }
            ]
          }
        }
      ]
    }
  }
}
```

## 🔒 错误处理

项目包含完善的错误处理机制：

- **401 Unauthorized**: API 密钥无效
- **403 Forbidden**: 权限不足
- **422 Invalid Request**: 请求参数错误
- **429 Too Many Requests**: 请求频率超限
- **5xx Server Errors**: 服务器错误

## 📈 性能优化

- 异步任务处理
- 智能重试机制
- 连接池管理
- 超时控制

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 📞 支持

如有问题，请查看：
- [Aidge API 文档](https://aidge.yuque.com/org-wiki-aidge-bzb63a/brbggt/skwawz0dmll1t5z8)
- [项目 Issues](../../issues) 