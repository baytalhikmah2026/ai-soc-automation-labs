FROM python:3.14.11-slim
WORKDIR /worker
COPY requirements.txt .
RUN pip install --no-cache-dir --root-user-action=ignore -r requirements.txt
COPY lq_blocklist.py .
USER 1001
ENTRYPOINT ["python", "/worker/lq_blocklist.py"]
