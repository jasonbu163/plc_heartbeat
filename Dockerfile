# 使用Python作为基础镜像
FROM python:3.9

# 设置工作目录
WORKDIR /py-s7

# 复制应用代码到容器中
COPY . /py-s7

# 安装依赖项
RUN pip install --no-cache-dir -r requirements.txt

# 暴露应用端口
EXPOSE 8501

# 设置启动命令
CMD [ "streamlit", "run", "/src/app.py", "--server.address=0.0.0.0", "--server.port=8501"]