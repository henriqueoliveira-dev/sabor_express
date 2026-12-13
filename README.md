# 🍽️ Sabor Express

Sistema de gerenciamento de restaurantes desenvolvido em **Python**, com interface executada pelo terminal.

O projeto permite cadastrar restaurantes, visualizar os restaurantes cadastrados e controlar o status de funcionamento de cada estabelecimento.

Este projeto foi desenvolvido com foco no aprendizado dos fundamentos da linguagem Python, principalmente **listas, dicionários, funções, estruturas condicionais, laços de repetição, entrada de dados e manipulação de informações**.

---

## 📌 Sobre o projeto

O **Sabor Express** é uma aplicação simples de gerenciamento de restaurantes.

A aplicação mantém uma lista de restaurantes contendo informações como:

- Nome do restaurante
- Categoria
- Status de funcionamento

O usuário interage com o sistema através de um menu no terminal.

### Funcionalidades

- ✅ Cadastrar novos restaurantes
- ✅ Listar restaurantes cadastrados
- ✅ Visualizar categoria dos restaurantes
- ✅ Visualizar status de funcionamento
- ✅ Ativar ou desativar restaurantes
- ✅ Menu interativo pelo terminal
- ✅ Validação de opções inválidas

---

## 🖥️ Funcionamento

Ao iniciar a aplicação, o usuário encontra um menu com as seguintes opções:

```text
1. Cadastrar restaurante
2. Listar restaurantes
3. Alternar restaurante
4. Sair
```

### 1. Cadastrar restaurante

Permite inserir um novo restaurante informando:

```text
Nome do restaurante
Categoria
```

O restaurante é cadastrado inicialmente como **desativado**.

---

### 2. Listar restaurantes

Exibe os restaurantes cadastrados em formato de tabela:

```text
Nome do restaurante    | Categoria              | Status
-------------------------------------------------------------
Restaurante da Praça   | Japonesa               | desativado
Pizza Suprema          | Pizza                  | ativado
Sabor da Vila          | Comidas Brasileiras    | desativado
```

---

### 3. Alternar status

Permite alterar o estado de um restaurante.

Por exemplo:

```text
desativado → ativado
ativado → desativado
```

Essa alteração é realizada através do nome do restaurante informado pelo usuário.

---

## 🛠️ Tecnologias utilizadas

- **Python 3**
- `os` — utilizado para manipulação do terminal
- Estruturas de dados nativas do Python:
  - Listas
  - Dicionários
- Funções
- Estruturas condicionais
- Laços de repetição
- Tratamento de exceções

---

## 📂 Estrutura do projeto

```text
sabor-express/
│
├── app.py
└── README.md
```

> O nome do arquivo Python pode variar de acordo com a organização do projeto.

---

## 🚀 Como executar

### Pré-requisitos

É necessário ter o **Python 3** instalado no computador.

Para verificar a instalação:

```bash
python --version
```

ou:

```bash
py --version
```

### Clone o repositório

```bash
git clone https://github.com/SEU-USUARIO/sabor-express.git
```

Entre na pasta:

```bash
cd sabor-express
```

Execute o programa:

```bash
python app.py
```

No Windows, também pode ser utilizado:

```bash
py app.py
```

---

## 🧠 Conceitos praticados

Durante o desenvolvimento deste projeto foram praticados conceitos fundamentais de Python, incluindo:

### Variáveis

Armazenamento de informações utilizadas pela aplicação.

### Listas

Utilização de uma lista para armazenar os restaurantes cadastrados.

```python
restaurantes = [
    {
        "nome": "Pizza Suprema",
        "categoria": "Pizza",
        "ativo": True
    }
]
```

### Dicionários

Cada restaurante é representado por um dicionário contendo seus dados.

### Funções

O sistema foi dividido em diferentes funções para organizar as responsabilidades do programa.

Exemplos:

```python
cadastrar_novo_restaurante()
listar_restaurante()
alternar_estado_do_restaurante()
```

### Estruturas condicionais

Utilizadas para controlar o fluxo da aplicação:

```python
if
elif
else
```

### Laços de repetição

Utilizados para percorrer os restaurantes cadastrados.

```python
for restaurante in restaurantes:
```

### Tratamento de exceções

Utilização de `try` e `except` para lidar com entradas inválidas.

---

## 🎯 Objetivo de aprendizado

O principal objetivo deste projeto foi desenvolver uma aplicação prática utilizando os fundamentos da linguagem Python.

Além de praticar a sintaxe da linguagem, o projeto busca desenvolver a capacidade de:

- Organizar um programa em funções
- Trabalhar com estruturas de dados
- Criar menus interativos
- Manipular informações dinamicamente
- Criar regras utilizando condicionais
- Identificar e tratar entradas inválidas

---

## 🔄 Possíveis melhorias futuras

Como evolução do projeto, algumas funcionalidades podem ser adicionadas:

- [ ] Persistência dos dados em arquivo
- [ ] Banco de dados MySQL ou PostgreSQL
- [ ] Sistema de login
- [ ] Busca de restaurantes
- [ ] Exclusão de restaurantes
- [ ] Edição dos dados cadastrados
- [ ] Filtro por categoria
- [ ] Interface gráfica
- [ ] API utilizando FastAPI
- [ ] Testes automatizados

---

## 📚 Projeto de estudo

Este projeto faz parte da minha jornada de aprendizado em **Python e desenvolvimento de sistemas**.

A proposta é evoluir gradualmente a aplicação, começando pelos fundamentos da linguagem e posteriormente incorporando conceitos como **banco de dados, APIs, automação e desenvolvimento de aplicações**.

---

## 👨‍💻 Autor

**Henrique Oliveira**

Estudante de Análise e Desenvolvimento de Sistemas, com foco em desenvolvimento utilizando **Python, automação, backend e banco de dados**.

### GitHub

**henriqueoliveira-dev**

---

⭐ Se este projeto foi útil para seus estudos, considere deixar uma estrela no repositório!
