FROM python:3.12-slim

WORKDIR /app


COPY requirements.txt .

#RUN apt-get update && \
#    apt-get install -y gcc libpq-dev && \
#    apt-get clean && \
#    rm -rf /var/lib/apt/lists/* && \
#    pip install -r requirements.txt --no-cache-dir

RUN pip install -r requirements.txt --no-cache-dir


COPY . .
