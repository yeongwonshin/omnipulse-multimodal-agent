FROM python:3.12-slim
WORKDIR /worker
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY tasks.py ./
CMD ["python", "tasks.py"]
