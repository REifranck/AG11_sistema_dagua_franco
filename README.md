# Franco_Ag11_DSI_Recup

Atividade de **Recuperação - ETEC**
Aluno: **Franco Carlos Nunes Meneses**
Curso: **Desenvolvimento de Sistemas (DSI)**

---

## 📌 Sobre o projeto

Sistema simples em **Python** que simula o **monitoramento dos níveis de água**
de um reservatório, executado no **terminal** com mensagens **coloridas**
utilizando a biblioteca **colorama**.

Cada nível possui uma cor diferente para facilitar a visualização da
situação do reservatório.

---

## 🎨 Níveis monitorados

| Nível | Situação              | Cor      |
|-------|-----------------------|----------|
| 1     | Muito baixo (crítico) | Vermelho |
| 2     | Baixo                 | Amarelo  |
| 3     | Médio                 | Verde    |
| 4     | Alto                  | Ciano    |
| 5     | Muito alto (alerta)   | Azul     |

---

## 🗂️ Estrutura do projeto

```
Franco_Ag11_DSI_Recup/
├── monitor_agua.py      # Código principal
├── requirements.txt     # Dependências do projeto
├── .gitignore           # Arquivos ignorados pelo Git
└── README.md            # Este arquivo
```

---

## ▶️ Como executar

### 1. Pré-requisitos
- Ter o **Python 3** instalado
- Ter o **VS Code** (opcional, mas recomendado)

### 2. Instalar a biblioteca colorama

No terminal, dentro da pasta do projeto, execute:

```bash
pip install -r requirements.txt
```

Ou instale diretamente:

```bash
pip install colorama
```

### 3. Executar o programa

```bash
python monitor_agua.py
```

No Linux/Mac pode ser necessário usar:

```bash
python3 monitor_agua.py
```

---

## 🧠 Conceitos utilizados

- **Listas** -> para armazenar os 5 níveis de água
- **Funções** -> para organizar e reutilizar o código
- **Biblioteca colorama** -> para exibir mensagens coloridas
- **Style.RESET_ALL** -> para restaurar o estilo padrão do terminal
- **Boas práticas** -> código comentado, organizado e legível

---

## 👨‍🏫 Observação para o professor

O programa **não exige entrada de dados** do usuário.
Os valores dos níveis já estão definidos no código (simulação),
e o sistema apenas percorre a lista exibindo cada situação com
sua respectiva cor.

---

Feito com 💙 por **Franco Carlos Nunes Meneses**

