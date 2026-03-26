FROM python:3.12-slim

# System dependencies needed for Pillow image processing
RUN apt-get update && apt-get install -y --no-install-recommends \
    libjpeg-dev \
    libpng-dev \
    libwebp-dev \
    zlib1g-dev \
  && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project source
COPY . .

RUN apt-get update && apt-get install -y --no-install-recommends dos2unix \
  && dos2unix entrypoint.sh \
  && rm -rf /var/lib/apt/lists/*
RUN chmod +x entrypoint.sh

EXPOSE 8000

ENTRYPOINT ["./entrypoint.sh"]
