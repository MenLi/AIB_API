# Aidge API 项目设置指南

本指南将帮助你快速设置和配置 Aidge API 集成项目。

## 📋 前置要求

- Python 3.9 或更高版本
- pip 包管理器
- Git（可选）

## 🚀 快速设置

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
# Aidge API 配置
AIDGE_API_KEY=500086
AIDGE_API_SECRET=8AqVP68kOamaxC8wb9AWtKjNrCs8XMjj
AIDGE_BASE_URL=https://cn-api.aidc-ai.com

# Flask 应用配置
FLASK_HOST=0.0.0.0
FLASK_PORT=5000
FLASK_DEBUG=True
```

## 🔧 详细配置

### Aidge API 配置

1. **API Key**: `500086`
2. **API Secret**: `8AqVP68kOamaxC8wb9AWtKjNrCs8XMjj`
3. **Base URL**: `https://cn-api.aidc-ai.com`

这些是项目预设的 Aidge API 配置，可以直接使用。

### 环境变量说明

| 变量名 | 说明 | 示例值 |
|--------|------|--------|
| AIDGE_API_KEY | Aidge API 密钥 | 500086 |
| AIDGE_API_SECRET | Aidge API 密钥 | 8AqVP68kOamaxC8wb9AWtKjNrCs8XMjj |
| AIDGE_BASE_URL | Aidge API 基础URL | https://cn-api.aidc-ai.com |
| FLASK_HOST | Flask 服务主机 | 0.0.0.0 |
| FLASK_PORT | Flask 服务端口 | 5000 |
| FLASK_DEBUG | Flask 调试模式 | True |

## 🧪 测试配置

### 1. 测试环境变量
```bash
python run.py
```

如果配置正确，你会看到：
```
🚀 启动 Aidge API 服务
==================================================
🔍 检查环境变量配置...
✅ 环境变量配置正确
🌐 服务地址: http://0.0.0.0:5000
🔧 调试模式: True
==================================================
```

### 2. 测试 API 客户端
```bash
python test_real_image.py
```

### 3. 测试 Flask 应用
```bash
python test_flask_app.py
```

## 🚀 启动服务

### 开发模式
```bash
python run.py
```

### 生产模式
```bash
export FLASK_DEBUG=False
python run.py
```

## 📊 API 端点

启动服务后，你可以访问以下端点：

- `POST /api/aidge/submit` - 提交翻译任务
- `GET /api/aidge/result` - 查询任务结果
- `POST /api/aidge/translate` - 提交并等待结果
- `GET /api/aidge/status` - 获取服务状态

## 🔍 故障排除

### 常见问题

1. **环境变量未设置**
   ```
   ❌ 错误: 未设置 AIDGE_API_KEY 环境变量
   ```
   **解决方案**: 检查 `.env` 文件是否存在且包含正确的配置

2. **依赖安装失败**
   ```
   ModuleNotFoundError: No module named 'flask'
   ```
   **解决方案**: 重新安装依赖
   ```bash
   pip install -r requirements.txt
   ```

3. **API 调用失败**
   ```
   API request failed: 401 - Unauthorized
   ```
   **解决方案**: 检查 API 密钥和密钥是否正确

4. **网络连接问题**
   ```
   Request failed: Connection timeout
   ```
   **解决方案**: 检查网络连接和防火墙设置

### 调试技巧

1. **启用详细日志**
   ```bash
   export FLASK_DEBUG=True
   python run.py
   ```

2. **测试 API 连接**
   ```bash
   python test_real_image.py
   ```

3. **检查环境变量**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('AIDGE_API_KEY:', os.getenv('AIDGE_API_KEY'))"
   ```

## 📚 相关文档

- [Aidge API 文档](https://aidge.yuque.com/org-wiki-aidge-bzb63a/brbggt/skwawz0dmll1t5z8)
- [Flask 文档](https://flask.palletsprojects.com/)
- [Python 虚拟环境](https://docs.python.org/3/tutorial/venv.html)

## 🤝 获取帮助

如果遇到问题：

1. 检查本指南的故障排除部分
2. 查看项目 README.md
3. 检查 Aidge API 文档
4. 提交 Issue 到项目仓库

## 📝 更新日志

- **v1.0.0**: 初始版本，支持 Aidge 图片翻译 API
- 完整的异步任务处理
- 多语言翻译支持
- RESTful API 接口 