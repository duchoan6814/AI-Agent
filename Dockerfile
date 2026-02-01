# Base image
FROM python:3.11-slim

# 1. Tạo biến môi trường để Python không tạo file .pyc và buffer log
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Tạo user không phải root
RUN addgroup --system appgroup && adduser --system --ingroup appgroup --no-create-home appuser

# Set working dir
WORKDIR /app

# Copy dependencies trước để tận dụng cache
COPY requirements.txt .

# Cài dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

RUN chown -R appuser:appgroup /app

USER appuser

# Expose port
EXPOSE 8000

# Run server
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]