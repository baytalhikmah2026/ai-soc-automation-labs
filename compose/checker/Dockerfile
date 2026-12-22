# The front desk as a service: checks alerts against the contract
FROM python:3.14.11-slim
RUN pip install --no-cache-dir --root-user-action=ignore "jsonschema[format-nongpl]==4.26.0"
RUN useradd --create-home checker
USER checker
WORKDIR /app
CMD ["python", "tools/checker.py"]
