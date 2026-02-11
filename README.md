# 🤖 RPA - Automação de Pedidos

## 📌 Descrição do Projeto

Este projeto simula um **robô de automação de processos (RPA)** que valida e atualiza automaticamente pedidos em planilhas Excel, gerando logs e relatórios de execução.
Inclui uma **interface simples com botão** utilizando Streamlit, permitindo que qualquer usuário execute a automação sem abrir o terminal.

O objetivo principal é **reduzir retrabalho manual**, evitar erros de digitação e organizar o processo de forma escalável e monitorada.

---

## 🛠 Tecnologias e Bibliotecas

- **Python 3.9+**
- **Pandas** – Manipulação e leitura de dados
- **OpenPyXL** – Leitura e escrita de arquivos Excel
- **Logging** – Registro de execução e erros
- **Streamlit** – Interface gráfica simples
- **Re** – Validação de e-mails via expressão regular

---

## 📁 Estrutura do Projeto

```
automacao_pedidos/
│
├── dados/
│   └── pedidos.xlsx                 # Planilha original de pedidos
│
├── logs/
│   └── execucao.log                 # Logs detalhados da execução
│
├── relatorios/
│   └── relatorio_YYYYMMDD_HHMMSS.txt  # Relatórios gerados
│
├── automacao.py                     # Código da automação
├── app.py                           # Interface Streamlit com botão
└── README.md                        # Este arquivo
```

---

## ⚙ Requisitos

- **Python 3.9+**
- Bibliotecas Python instaladas:

```bash
pip install -r requirements.txt
```

- Planilha `pedidos.xlsx` dentro da pasta `dados`
- Estrutura de pastas conforme acima

---

## 🚀 Como Executar

### 1️⃣ Instalar Dependências

Se você não tiver o `requirements.txt`, instale manualmente:

```bash
pip install pandas openpyxl streamlit
```

---

### 2️⃣ Rodar a Interface

No terminal, dentro da pasta do projeto:

```bash
streamlit run app.py
```

- Ignore o campo de e-mail na primeira execução apenas pressionando **Enter**
- O navegador abrirá com a interface

---

### 3️⃣ Executar o Robô

- Clique em **▶️ Processar Pedidos**
- O robô realizará:

1. Ler a planilha `pedidos.xlsx`
2. Validar dados:
   - E-mail válido
   - Valor maior que zero

3. Atualizar coluna **Status**:
   - `Aprovado` → dados válidos
   - `Erro - Dados inválidos` → dados incorretos

4. Salvar nova planilha: `dados/pedidos_atualizados.xlsx`
5. Gerar relatório em `relatorios/`
6. Registrar logs em `logs/execucao.log`

---

## 📊 Resultado Esperado

- Planilha atualizada automaticamente com **Status** correto
- Relatório de execução com:
  - Total de pedidos processados
  - Quantidade de aprovados
  - Quantidade de erros
  - Taxa de sucesso (%)

- Logs detalhados de cada linha processada

---

## 💡 Observações

- Código organizado em funções para facilitar manutenção
- Tratamento de exceções por linha identifica erros individualmente
- Interface Streamlit simula **painel de controle de RPA**
- Pode ser escalado para múltiplas planilhas ou integração com sistemas web

---

## ⚡ Contato

- Desenvolvido por: **Samara Cariolano**
- GitHub: (https://github.com/samaracariolano)

---

## 📦 Arquivo `requirements.txt`

```
pandas
openpyxl
streamlit
```
