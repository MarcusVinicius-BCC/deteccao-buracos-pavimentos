# 🛣️ Sistema Inteligente para Classificação de Buracos em Pavimentos Asfálticos utilizando Deep Learning

Projeto desenvolvido como Trabalho Final da disciplina de **Inteligência Artificial**, do curso de **Bacharelado em Sistemas de Informação**, da **Universidade Federal do Oeste do Pará (UFOPA)**.

---

## 📚 Informações da Disciplina

**Disciplina:** Inteligência Artificial

**Instituição:** Universidade Federal do Oeste do Pará (UFOPA)

**Período Letivo:** 2026

**Professor:** Guilherme Conde

---

## 👥 Integrantes

- Marcus Vinicius Campos Da silva

---

# 📖 Descrição do Projeto

Este projeto apresenta uma aplicação baseada em Inteligência Artificial para classificação automática de imagens de pavimentos asfálticos, identificando a presença ou ausência de buracos.

Para isso foi utilizada uma Rede Neural Convolucional (CNN) baseada na arquitetura **EfficientNetB0**, treinada por meio da técnica de **Transfer Learning**, utilizando imagens previamente rotuladas em duas classes:

- Pavimento Normal
- Pavimento com Buraco

Além do treinamento do modelo, foi desenvolvida uma interface web utilizando **Streamlit**, permitindo que qualquer usuário envie uma imagem e obtenha automaticamente a classificação realizada pela rede neural.

---

# 🎯 Objetivos

O objetivo deste projeto é demonstrar a aplicação de técnicas de Aprendizado Profundo na inspeção automatizada de pavimentos, oferecendo uma solução simples, funcional e de fácil utilização para fins acadêmicos.

---

# 🛠 Tecnologias Utilizadas

- Python 3.11
- TensorFlow
- Keras
- EfficientNetB0
- Streamlit
- NumPy
- Pillow
- Matplotlib
- Scikit-Learn

---

# 📂 Estrutura do Projeto

```
Projeto_Deteccao_Buracos/

│
├── app.py
├── modelo_potholes.h5
├── requirements.txt
│
├── assets/
│   ├── banner.png
│   └── logo.png
│
├── exemplos/
│   ├── normal.jpg
│   └── buraco.jpg
│
└── README.md
```

---

# ⚙️ Instalação

## 1. Clone o repositório

```bash
git clone LINK_DO_REPOSITORIO
```

---

## 2. Acesse a pasta

```bash
cd Projeto_Deteccao_Buracos
```

---

## 3. Crie um ambiente virtual (Opcional)

Windows

```bash
python -m venv venv
```

Ative o ambiente

```bash
venv\Scripts\activate
```

---

## 4. Instale as dependências

```bash
pip install -r requirements.txt
```

---

# ▶️ Executando a aplicação

Após instalar todas as dependências, execute:

```bash
streamlit run app.py
```

O navegador abrirá automaticamente com a interface do sistema.

---

# 📋 Dependências

As dependências encontram-se no arquivo:

```
requirements.txt
```

Principais bibliotecas utilizadas:

- streamlit
- tensorflow
- keras
- numpy
- pillow
- matplotlib
- scikit-learn

---

# 🖼 Como utilizar

1. Execute a aplicação.

2. Clique em **Escolha uma imagem**.

3. Selecione uma fotografia do pavimento.

4. Clique em **Analisar imagem**.

5. O sistema exibirá:

- Classe prevista;
- Probabilidade da classificação;
- Tempo de processamento.

---

# 📊 Base de Dados

O treinamento foi realizado utilizando um conjunto de imagens contendo pavimentos classificados em duas categorias:

- Normal
- Buraco

Caso a base de dados não possa ser disponibilizada diretamente neste repositório devido ao tamanho do arquivo, ela poderá ser acessada através do seguinte link:

**Dataset:**
link: https://www.kaggle.com/api/v1/datasets/download/atulyakumar98/pothole-detection-dataset?dataset_version_number=4

---

# 📷 Exemplos de Uso

## Tela Inicial

*![alt text](image.png)*

---

## Classificação de Pavimento Normal
*![alt text](image-2.png)*

---

## Classificação de Buraco

*![alt text](image-1.png)*

---

# 🎥 Vídeo Demonstrativo

O funcionamento completo da aplicação pode ser visualizado no vídeo disponível em:

[https://youtu.be/KLySaDupvL8?si=2jfpiTCENvlcysXC]

---

# 📈 Resultados

O modelo apresentou desempenho satisfatório na classificação das imagens utilizadas durante os testes, demonstrando a viabilidade da utilização de técnicas de Deep Learning para auxiliar processos de inspeção automatizada de pavimentos.

---

# 🚀 Trabalhos Futuros

Entre as melhorias previstas destacam-se:

- Ampliação da base de dados;
- Inclusão de novos tipos de defeitos no pavimento;
- Utilização de modelos de detecção de objetos (YOLO);
- Integração com GPS para georreferenciamento;
- Desenvolvimento de versão para dispositivos móveis.

---

# 📄 Licença

Este projeto foi desenvolvido exclusivamente para fins acadêmicos como requisito de avaliação da disciplina de Inteligência Artificial da Universidade Federal do Oeste do Pará (UFOPA).

O uso deste código para fins educacionais é permitido mediante a devida citação dos autores.

---

# 📬 Contato

Em caso de dúvidas ou sugestões, entre em contato com o autor do projeto através do GitHub.

```