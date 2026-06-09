# Cálculo de Monocondução Ferroviária

## Descrição

Este projeto foi desenvolvido como parte da disciplina **Complexidade e Análise de Algoritmos**, ministrada pelo professor **Evaldo**.

O objetivo é implementar um algoritmo capaz de calcular o **tempo líquido de monocondução** de um maquinista ferroviário, considerando os períodos em que outros maquinistas participaram da condução da composição.

A solução utiliza a técnica de **fusão de intervalos (Interval Merging)** para evitar contagens duplicadas em períodos sobrepostos de coparticipação.

---

## Problema

Uma concessionária ferroviária precisa determinar o tempo exato em que um maquinista operou sozinho na cabine do trem.

Durante a jornada do maquinista principal podem ocorrer entradas e saídas de outros maquinistas para condução compartilhada.

O sistema deve:

1. Receber o horário de início e término da jornada.
2. Receber os intervalos de participação dos demais maquinistas.
3. Calcular o tempo total de condução compartilhada.
4. Retornar o tempo líquido de monocondução.

---

## Estrutura do Projeto

```text
ProjetoMonoconducao/
│
├── intervalo.py
├── monoconducao.py
├── README.md
└── relatorio.pdf
```

### Arquivos

| Arquivo         | Descrição                                                     |
| --------------- | ------------------------------------------------------------- |
| intervalo.py    | Classe responsável pela representação dos intervalos de tempo |
| monoconducao.py | Implementação do algoritmo principal                          |
| README.md       | Documentação do projeto                                       |
| relatorio.pdf   | Documento técnico da atividade                                |

---

## Requisitos

* Python 3.10 ou superior

Verificar a versão instalada:

```bash
python --version
```

ou

```bash
python3 --version
```

---

## Como Executar

### 1. Clone ou baixe o projeto

```bash
git clone https://github.com/RicardoGrosman/CalculoDoTempoDeMonoconducaoEmOperacoesFerroviarias.git
```

ou extraia o arquivo compactado fornecido.

### 2. Acesse a pasta do projeto

```bash
cd ProjetoMonoconducao
```

### 3. Execute o programa

```bash
python monoconducao.py
```

ou

```bash
python3 monoconducao.py
```

---

## Exemplo de Entrada

Jornada do maquinista principal:

```text
09:00 até 15:33
```

Períodos de condução compartilhada:

```text
10:00 até 10:30
10:20 até 11:00
13:00 até 13:30
```

---

## Exemplo de Saída

```text
Tempo total de monocondução:
05h03min
```

---

## Estratégia Utilizada

O algoritmo executa as seguintes etapas:

1. Conversão dos horários para minutos.
2. Ordenação dos intervalos de coparticipação.
3. Mesclagem de intervalos sobrepostos.
4. Cálculo do tempo total compartilhado.
5. Subtração do tempo compartilhado da jornada total.

---

## Complexidade Assintótica

Seja **n** o número de intervalos de participação registrados.

### Ordenação

```text
O(n log n)
```

### Mesclagem dos intervalos

```text
O(n)
```

### Soma dos períodos compartilhados

```text
O(n)
```

### Complexidade Total

```text
O(n log n)
```

### Complexidade Espacial

```text
O(n)
```

---

## Exemplo de Código Principal

```python
resultado = calcular_monoconducao(
    inicio_jornada,
    fim_jornada,
    intervalos
)

print(formatar_duracao(resultado))
```

---

## Tecnologias Utilizadas

* Python 3
* PyCharm Community Edition
* Git (opcional)

---

## Fundamentação Teórica

A solução baseia-se no problema clássico de fusão de intervalos (Merge Intervals), amplamente utilizado em:

* Sistemas de agendamento
* Processamento de eventos temporais
* Escalonamento de tarefas
* Gerenciamento de recursos compartilhados

---

## Autores

Davi dos Santos Morais | Ricardo de Oliveira Grosman

Disciplina: Complexidade e Análise de Algoritmos

Professor: Evaldo de Oliveira Silva

---

## Referências
Referência da Linguagem Python:
PYTHON SOFTWARE FOUNDATION. Python Documentation. Disponível em: <https://docs.python.org/3/>. Acesso em: 8 jun. 2026.
Referência da Ferramenta VS Code:
MICROSOFT. Visual Studio Code Documentation. Disponível em: <https://code.visualstudio.com/docs>. Acesso em: 8 jun. 2026.
Referência da IA (ChatGPT):
OPENAI. ChatGPT (modelo GPT-5.5). Ferramenta de inteligência artificial utilizada como apoio à pesquisa, estruturação textual e revisão do trabalho acadêmico. Disponível em: <https://chatgpt.com/>. Acesso em: 8 jun. 2026.
Ferramentas Utilizadas:
• Python 3.11.9
• Visual Studio Code
• ChatGPT (OpenAI) como ferramenta de apoio à pesquisa, revisão textual e estruturação do relatório.
CORMEN, Thomas H.; LEISERSON, Charles E.; RIVEST, Ronald L.; STEIN, Clifford. Algoritmos: teoria e prática. 3. ed. Rio de Janeiro: Elsevier, 2012.
GOODRICH, Michael T.; TAMASSIA, Roberto; GOLDWASSER, Michael H. Estruturas de dados e algoritmos em Python. Porto Alegre: Bookman, 2015.
MICROSOFT. Visual Studio Code Documentation. Disponível em: <https://code.visualstudio.com/docs>. Acesso em: 8 jun. 2026.
OPENAI. ChatGPT (modelo GPT-5.5). Ferramenta de inteligência artificial utilizada como apoio à pesquisa, estruturação textual e revisão do trabalho acadêmico. Disponível em: <https://chatgpt.com/>. Acesso em: 8 jun. 2026.
PYTHON SOFTWARE FOUNDATION. Python Documentation. Disponível em: <https://docs.python.org/3/>. Acesso em: 8 jun. 2026.
SZWARCFITER, Jayme Luiz; MARKENZON, Lilian. Estruturas de Dados e seus Algoritmos. 3. ed. Rio de Janeiro: LTC, 2010.
ZIVIANI, Nivio. Projeto de Algoritmos: com implementações em Python e C++. São Paulo: Cengage Learning, 2018.
