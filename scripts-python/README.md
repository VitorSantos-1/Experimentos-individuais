# Scripts Python — NLP (BERT), Automação RPA & Utilitários

Conjunto de **7 scripts Python independentes** voltados à experimentação rápida de protótipos de **Processamento de Linguagem Natural (NLP)**, **automação de interface desktop (RPA)** e utilitários de linha de comando.

---

## Protótipo em Destaque: Analisador de Sentimentos em Português (BERT + Streamlit)

- **`sistema_avaliacao_cliente.py`** (64 linhas): aplicação web interativa construída em **Streamlit** que utiliza `transformers.pipeline` (modelo **BERT** da Hugging Face) para classificar automaticamente a polaridade de avaliações de clientes em português.

```mermaid
flowchart LR
    U["Texto da Avaliação<br/>(Interface Streamlit)"] --> P["Hugging Face Pipeline<br/>Modelo BERT"]
    P --> R["Classificação de Sentimento<br/>e Score de Confiança"]
```

```bash
pip install streamlit transformers torch
streamlit run sistema_avaliacao_cliente.py
```

---

## Demais Scripts & Automações do Módulo

| Arquivo | Linhas | Propósito & Funcionamento | Bibliotecas |
| :--- | :---: | :--- | :--- |
| `aula.py` | 129 | Automação passo a passo (RPA) que lê base tabular em `pandas` e executa preenchimentos automatizados via `pyautogui` | `pandas` `pyautogui` |
| `auxiliar_aula.py` | 6 | Utilitário de calibração para capturar coordenadas $(x, y)$ do mouse na tela antes de mapear fluxos RPA | `pyautogui` `time` |
| `extra.py` & `exemplos_do_extra.py` | 166 / 65 | Experimentos complementares de manipulação tabular e plotagem gráfica | `pandas` `numpy` `matplotlib` |
| `códigos.py` | 46 | Utilitário de orquestração e execução de subprocessos via sistema operacional | `subprocess` `sys` `os` |
| `main.py` | 12 | Script introdutório de entrada de usuário e controle condicional | Python padrão |
