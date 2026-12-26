sudo docker run -p 8084:8888     -v $(pwd)/ipynb/archive:/app/ipynb 293458adc5c7

o mio-jupyter-ipynb as image name



# 📘 Jupyter Notebook Docker Image (Python 3.10)
mio-jupyter-ipynb
mio-jupyter-ipynb## Overview

This **Jupyter Notebook** Docker image provides an isolated, minimal environment based on **Python 3.10** for running Jupyter notebooks. It is designed to be simple to deploy, lightweight, and efficient, making it ideal for personal projects, testing, data analysis, and scientific computing.

---

## 🚀 Quick Start Guide

### ▶️ Running the Container (Interactive Mode)

To run the container interactively and expose Jupyter Notebook on port `8084`:

```bash
docker run -p 8084:8888 yourusername/jupyter-python

```build
sudo docker build -t mio-jupyter-ipynb .

 
sudo docker run -p 8084:8888 \
    -v $(pwd)/ipynb:/app/ipynb \
    mio-jupyter-ipynb



