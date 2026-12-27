# Scripts Python — NLP (BERT), Automação RPA & Utilitários

Conjunto de **7 scripts Python independentes** voltados à experimentação rápida de protótipos de Processamento de Linguagem Natural (NLP), automação de interface (RPA) e utilitários de linha de comando.

---

## Protótipo Principal: Analisador de Sentimentos em Português (BERT + Streamlit)

- **`sistema_avaliacao_cliente.py`** (64 linhas): aplicação web interativa em **Streamlit** que utiliza `transformers.pipeline` (modelo **BERT** via Hugging Face) para classificar automaticamente o sentimento de avaliações de clientes em português.

```bash
pip install streamlit transformers torch
streamlit run sistema_avaliacao_cliente.py
```

---

## Demais Scripts do Módulo

| Arquivo | Linhas | Propósito | Bibliotecas |
| :--- | :---: | :--- | :--- |
| `aula.py` | 129 | Automação passo a passo (RPA) lendo base tabular e interagindo com interface desktop | `pandas` `pyautogui` |
| `auxiliar_aula.py` | 6 | Utilitário de calibração para capturar coordenadas do cursor na tela antes de rotinas RPA | `pyautogui` `time` |
| `extra.py` & `exemplos_do_extra.py` | 166 / 65 | Experimentos complementares de manipulação e plotagem | `pandas` `numpy` `matplotlib` |
| `códigos.py` | 46 | Utilitário de execução de subprocessos e rotinas de sistema | `subprocess` `sys` `os` |
| `main.py` | 12 | Script introdutório de entrada/decisão condicional | Python padrão |
