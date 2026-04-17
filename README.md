# 中文 AI 文本工具 API

基于 FastAPI + Groq (llama3-8b-8192) 的中文文本处理服务。

## 接口列表

### GET /
健康检查

### POST /polish
**中文文本润色** - 使文本更流畅、专业

```json
{"text": "你要润色的文本"}
```

### POST /summarize
**文章摘要生成** - 提炼 3-5 句核心摘要

```json
{"text": "你的文章内容"}
```

### POST /title
**标题生成** - 生成 5 个吸引眼球的标题

```json
{"text": "你的文章内容"}
```

### POST /sentiment
**情感分析** - 返回情感倾向、分数和理由

```json
{"text": "你要分析的文本"}
```

响应示例：
```json
{"result": "{\"sentiment\": \"正面\", \"score\": 85, \"reason\": \"...\"}"}
```

## 部署

### 环境变量
| 变量名 | 说明 |
|--------|------|
| `GROQ_API_KEY` | Groq API 密钥（必填） |

### Render 部署
1. Fork 本仓库
2. 在 [Render](https://render.com) 创建 Web Service，连接仓库
3. 设置环境变量 `GROQ_API_KEY`
4. 自动部署完成

### 本地运行
```bash
pip install -r requirements.txt
export GROQ_API_KEY=your_key_here
uvicorn main:app --reload
```

API 文档：http://localhost:8000/docs
