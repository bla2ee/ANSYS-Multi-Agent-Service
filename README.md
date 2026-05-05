# ANSYS Multi-Agent Service (FastAPI)

## 功能
- ANSYS 日志解析
- 失败分类
- 知识库入库 + RAG 检索

## 运行（本地）
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Docker
```bash
docker compose up --build
```

## API
- `POST /ingest/log` 解析日志并入库
- `POST /classify` 失败分类
- `POST /rag/query` RAG 检索
- `GET /health` 健康检查

## 样例
```bash
curl -X POST http://localhost:8000/ingest/log \
  -H "Content-Type: application/json" \
  -d '{"case_id":"case_001","log_text":"*** ERROR *** Negative volume element detected..."}'
```
```bash
curl -X POST http://localhost:8000/classify \
  -H "Content-Type: application/json" \
  -d '{"log_text":"Time step too small. Iteration diverged."}'
```
```bash
curl -X POST http://localhost:8000/rag/query \
  -H "Content-Type: application/json" \
  -d '{"query":"negative volume element fix?"}'
```
