FROM debian:bookworm-slim

RUN apt-get update && apt-get install -y \
    openjdk-17-jdk \
    python3 \
    python3-pip \
    curl \
    unzip \
    && rm -rf /var/lib/apt/lists/*

RUN useradd -m -u 1000 user

ENV GHIDRA_ZIP=ghidra_11.0.1_PUBLIC_20240130.zip
ENV GHIDRA_URL=https://github.com/NationalSecurityAgency/ghidra/releases/download/Ghidra_11.0.1_build/${GHIDRA_ZIP}
ENV GHIDRA_INSTALL_DIR=/opt/ghidra

RUN mkdir -p ${GHIDRA_INSTALL_DIR} && \
    curl -L ${GHIDRA_URL} -o ${GHIDRA_ZIP} && \
    unzip -q ${GHIDRA_ZIP} && \
    mv ghidra_11.0.1_PUBLIC/* ${GHIDRA_INSTALL_DIR}/ && \
    rm ${GHIDRA_ZIP} && \
    chown -R user:user ${GHIDRA_INSTALL_DIR}


WORKDIR /app
COPY requirements.txt .

RUN pip3 install --no-cache-dir -r requirements.txt --break-system-packages

COPY --chown=user . .
RUN mkdir -p /tmp/uploads && chmod 777 /tmp/uploads

ENV GHIDRA_HEADLESS_PATH=/opt/ghidra/support/analyzeHeadless
ENV PYTHONUNBUFFERED=1

USER user
EXPOSE 7860
CMD ["python3", "app.py"]