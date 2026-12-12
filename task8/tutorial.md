run:
```bash
sudo apt update && sudo apt install -y swi-prolog

ollama pull llama3.2

pip install -qU langchain langchain-ollama pyswip

python kbstudy_test.py
```