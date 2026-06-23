# Quickstart

## 1. 환경 준비

```bash
cp .env.example .env
```

기본값은 외부 모델 키 없이 작동하는 `mock` 모드입니다.

## 2. Docker Compose 실행

```bash
docker compose up --build
```

서비스:

- API: `http://localhost:8080/docs`
- Frontend: `http://localhost:5173`
- Redis: `localhost:6379`
- Postgres: `localhost:5432`
- MinIO: `http://localhost:9001`

## 3. 텍스트 케이스 생성

```bash
curl -X POST http://localhost:8080/v1/intake/text \
  -H "Content-Type: application/json" \
  -d @sample_data/request_text_case.json
```

## 4. 파일 포함 케이스 생성

```bash
curl -X POST http://localhost:8080/v1/intake/files \
  -F tenant_id=demo-public-agency \
  -F source=citizen-portal \
  -F title="불법 주정차 및 보행자 위험" \
  -F text="첨부 영상과 녹취를 확인해주세요." \
  -F files=@sample_data/sample_transcript.txt
```

## 5. 스모크 테스트

```bash
python scripts/smoke_test.py
```

## 6. 프론트엔드만 로컬 실행

```bash
cd frontend
npm install
npm run dev
```

## 7. 백엔드만 로컬 실행

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload --port 8080
```
