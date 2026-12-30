
# DK TECH Automation

Automação desenvolvida em Python para identificar, classificar e organizar informações sobre arquivos presentes em um diretório.

O projeto tem como objetivo automatizar tarefas de gerenciamento de arquivos, facilitando a identificação de diferentes formatos e a geração de relatórios com informações sobre os arquivos encontrados.


## Funcionalidades

- Identificação automática de arquivos por extensão.
- Classificação de arquivos em diferentes categorias.
- Contagem de arquivos por categoria.
- Identificação de arquivos com extensões não reconhecidas.
- Listagem dos nomes dos arquivos encontrados.
- Registro da data e hora da execução.
- Geração automática de relatório em formato TXT.


## Tecnologias utilizadas

- **Python 3:** linguagem utilizada no desenvolvimento da automação.
- **Pathlib:** biblioteca utilizada para trabalhar com caminhos e arquivos.
- **Datetime:** biblioteca utilizada para registrar a data e hora da execução.
- **Git:** ferramenta de controle de versão.
- **GitHub:** plataforma de hospedagem e versionamento do código.


## Estrutura do projeto

```text
dk-tech-automation/
│
├── app/
│   └── classificar.py
│
├── arquivos/
│   └── Arquivos utilizados nos testes
│
├── .gitignore
└── README.md
```


## Como executar o projeto

### 1. Pré-requisitos

- Python instalado.
- Git instalado.

### 2. Clonar o repositório

```bash
git clone https://github.com/kaelsilva01/dk-tech-automation.git
```

### 3. Entrar na pasta do projeto

```bash
cd dk-tech-automation
```

### 4. Executar a automação

```bash
python app/classificar.py
```

O programa analisará os arquivos presentes no diretório `arquivos/` e gerará um relatório chamado `relatorio_arquivos.txt` na pasta principal do projeto.
