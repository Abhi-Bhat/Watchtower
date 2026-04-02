FROM python:3.10-slim

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir flask scikit-learn numpy

CMD ["python", "agent.py"]