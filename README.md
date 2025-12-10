# Dashboard Saúde & Finanças
#### Video Demo: [YouTube Link](https://youtu.be/SEU_VIDEO_AQUI)
#### Description:

## 📋 Sobre o Projeto

Este é o meu **Projeto Final do CS50x** - Introduction to Computer Science da Universidade de Harvard. O **Dashboard Saúde & Finanças** é uma aplicação web desenvolvida em Python/Flask que integra indicadores de saúde pessoal (IMC, passos diários) com gestão financeira (saldo, receitas, despesas) numa interface unificada e intuitiva.

A motivação para este projeto surgiu da necessidade de ter uma visão consolidada do bem-estar pessoal. Muitas vezes usamos aplicações separadas para monitorizar saúde e finanças, mas ambos os aspetos estão interligados na nossa qualidade de vida.

---

## 🎯 Funcionalidades

### Dashboard Principal
- Visualização do IMC com classificação automática (OMS)
- Contador de passos diários com barra de progresso
- Saldo financeiro atual com resumo de receitas/despesas
- Últimas transações financeiras

### Página de Saúde
- Calculadora de IMC interativa
- Tabela de classificação de IMC
- Dicas sobre benefícios da atividade física

### Página de Finanças
- Calculadora de orçamento pessoal
- Simulador da regra 50/30/20
- Dicas de poupança

### Página Sobre
- Informações sobre o projeto e tecnologias utilizadas

---

## 📂 Estrutura do Projeto

```
CS50-Final-Project/
│
├── PS0_IMC/                    # Problem Set 0 - Calculadora IMC (Python)
│   └── imc.py
│
├── PS1_Orcamento/              # Problem Set 1 - Orçamento (C)
│   └── orcamento.c
│
├── PS2_Monitor_Passos/         # Problem Set 2 - Monitor Passos (C)
│   └── passos.c
│
├── PS3_Algorithms/             # Problem Set 3 - Algoritmos (C)
│   └── algoritmos.c
│
├── PS4_Memory/                 # Problem Set 4 - Memória (C)
│   └── memoria.c
│
├── PS5_DataStructures/         # Problem Set 5 - Estruturas de Dados (C)
│   └── estruturas.c
│
├── PS6_Python/                 # Problem Set 6 - Python
│   └── analise_habitos.py
│
├── PS7_SQL/                    # Problem Set 7 - SQL
│   └── base_dados.sql
│
├── PS8_Web/                    # Problem Set 8 - Web
│   └── website.py
│
├── PS9_Financas/               # Problem Set 9 - Finanças (Python)
│   └── planeador.py
│
├── PS10_Final/                 # 🚀 PROJETO FINAL
│   ├── app.py                  # Servidor Flask principal
│   ├── requirements.txt        # Dependências Python
│   ├── dashboard.db            # Base de dados SQLite (gerada automaticamente)
│   ├── static/
│   │   └── style.css           # Estilos CSS
│   └── templates/
│       ├── dashboard.html      # Página principal
│       ├── saude.html          # Página de saúde
│       ├── financas.html       # Página de finanças
│       └── sobre.html          # Página sobre
│
└── README.md                   # Este ficheiro
```

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Uso |
|------------|-----|
| **Python 3** | Linguagem principal do backend |
| **Flask** | Framework web para criar o servidor |
| **SQLite** | Base de dados para armazenar informações |
| **HTML5** | Estrutura das páginas web |
| **CSS3** | Estilos e design responsivo |
| **JavaScript** | Interatividade no frontend |
| **Jinja2** | Sistema de templates do Flask |

---

## 📖 Conceitos CS50 Aplicados

Este projeto integra conhecimentos adquiridos ao longo de todo o curso CS50x:

1. **Semanas 1-5 (C)**: Fundamentos de programação, algoritmos, estruturas de dados e gestão de memória
2. **Semana 6 (Python)**: Transição para Python, sintaxe e bibliotecas
3. **Semana 7 (SQL)**: Bases de dados relacionais e queries
4. **Semanas 8-9 (Web)**: HTML, CSS, JavaScript e Flask
5. **Semana 10 (Final Project)**: Integração de todos os conceitos

---

## 🚀 Como Executar

### Pré-requisitos
- Python 3.8 ou superior
- pip (gestor de pacotes Python)

### Instalação

1. **Clonar o repositório**
```bash
git clone https://github.com/MariaSambe/Cs50-Final-Project-Maria-Samb-.git
cd Cs50-Final-Project-Maria-Samb-/PS10_Final
```

2. **Criar ambiente virtual (recomendado)**
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

3. **Instalar dependências**
```bash
pip install -r requirements.txt
```

4. **Executar a aplicação**
```bash
python app.py
```

5. **Abrir no browser**
```
http://localhost:5000
```

---

## 📸 Screenshots

### Dashboard Principal
O dashboard mostra uma visão geral com:
- Card de IMC com classificação colorida
- Progresso de passos diários
- Saldo financeiro atual
- Lista de transações recentes

### Página de Saúde
Calculadora interativa de IMC com feedback visual imediato.

### Página de Finanças
Ferramentas de gestão financeira incluindo o simulador 50/30/20.

---

## 🎓 Decisões de Design

### Por que Flask?
Escolhi Flask por ser um framework leve e flexível, ideal para projetos de pequena/média dimensão. A sua simplicidade permite focar na lógica da aplicação sem overhead desnecessário.

### Por que SQLite?
SQLite é perfeito para este projeto porque:
- Não requer servidor de base de dados separado
- O ficheiro `.db` é portátil
- Suporta todas as operações SQL necessárias

### Design Responsivo
O CSS foi desenvolvido com abordagem mobile-first, garantindo boa experiência em qualquer dispositivo.

### Cores e UX
O gradiente roxo/azul transmite confiança e modernidade. Os cards com sombras e animações suaves melhoram a experiência do utilizador.

---

## 🔮 Melhorias Futuras

- [ ] Sistema de autenticação de utilizadores
- [ ] Gráficos de evolução temporal
- [ ] Exportação de relatórios em PDF
- [ ] Integração com APIs de fitness (Google Fit, Apple Health)
- [ ] Notificações e lembretes
- [ ] Modo escuro

---

## 👩‍💻 Sobre a Autora

**Maria Sambé**

Estudante de CS50x - Harvard University  
Apaixonada por tecnologia e desenvolvimento de software.

- GitHub: [@MariaSambe](https://github.com/MariaSambe)
- CS50x: [Harvard CS50](https://cs50.harvard.edu/x/)

---

## 📜 Licença

Este projeto foi desenvolvido como parte do curso CS50x da Harvard University.

© 2025 Maria Sambé - Todos os direitos reservados.

---

## 🙏 Agradecimentos

- **David J. Malan** e toda a equipa do CS50 por este curso incrível
- **Harvard University** pela disponibilização gratuita do curso
- Comunidade CS50 pelo apoio e recursos partilhados

---

*This is CS50!* 🎓
