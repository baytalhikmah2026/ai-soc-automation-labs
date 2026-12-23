FROM python:3.14.11-slim
WORKDIR /worker
COPY requirements.txt .
RUN pip install --no-cache-dir --root-user-action=ignore -r requirements.txt
COPY lq_lookup.py lq_judge.py lq_reputation.py ./
COPY data ./data
# Not root: the same number that Cortex itself uses
USER 1001
ENTRYPOINT ["python", "/worker/lq_reputation.py"]
