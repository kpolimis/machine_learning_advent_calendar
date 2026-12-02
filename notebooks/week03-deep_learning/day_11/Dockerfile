
FROM python:3.10-slim
WORKDIR /workspace
COPY ../../../../requirements.txt /workspace/
RUN pip install --no-cache-dir -r requirements.txt
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--allow-root", "--NotebookApp.token=mladvent"]
