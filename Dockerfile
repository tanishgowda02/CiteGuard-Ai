# 1. Start with a lightweight Python 3.12 image
FROM python:3.12-slim

# 2. Set the working folder inside the container
WORKDIR /app

# 3. Copy and install dependencies first (faster rebuilds via caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy the rest of your project code (respecting .dockerignore)
COPY . .

# 5. Document the port FastAPI runs on
EXPOSE 8000

# 6. Start the FastAPI server when the container launches
CMD ["uvicorn", "src.api:app", "--host", "0.0.0.0", "--port", "8000"]