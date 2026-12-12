FROM python:3.11-slim
WORKDIR /srv
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 HF_HOME=/srv/models OMP_NUM_THREADS=1
COPY requirements-cloud.txt .
RUN pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu torch==2.6.0+cpu
RUN pip install --no-cache-dir -r requirements-cloud.txt
RUN python -c "from sentence_transformers import SentenceTransformer, CrossEncoder; SentenceTransformer('all-MiniLM-L6-v2'); CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')"
ENV HF_HUB_OFFLINE=1 FACULTY_DATABASE_URL=sqlite:////data/learning_platform.db
COPY . .
RUN mkdir -p /data
EXPOSE 8080
CMD ["sh", "-c", "exec uvicorn gateway:app --host 0.0.0.0 --port ${PORT:-8080}"]
