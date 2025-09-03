
# Minimal production-ish Python image
FROM python:3.10-slim

# Create non-root user
RUN useradd -m appuser

WORKDIR /app

COPY app/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY app /app

# Drop privileges
USER appuser

EXPOSE 5000
ENV PORT=5000

CMD ["python", "app.py"]
