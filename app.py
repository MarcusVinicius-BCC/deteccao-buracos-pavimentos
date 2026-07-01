import streamlit as st
import numpy as np
import time
import os
from PIL import Image
from tensorflow.keras.models import load_model
from tensorflow.keras.applications.efficientnet import preprocess_input

# ===========================
# CONFIGURAÇÃO DA PÁGINA
# ===========================
st.set_page_config(
    page_title="Detecção de Buracos",
    page_icon="🛣️",
    layout="wide"
)

# ===========================
# CARREGAR MODELO
# ===========================
@st.cache_resource
def carregar_modelo():
    # Adicionado try-except para evitar a quebra do app caso o modelo não seja encontrado
    try:
        return load_model("modelo_potholes.h5")
    except Exception:
        return None

modelo = carregar_modelo()

# ===========================
# SIDEBAR
# ===========================
with st.sidebar:
    logo_path = os.path.join("assets", "logo.png")
    if os.path.exists(logo_path):
        st.image(logo_path, width=180)
    
    st.title("Projeto IA")
    st.success("🟢 Sistema Online")
    st.divider()
    
    st.markdown("### 🤖 Modelo")
    st.write("EfficientNetB0")
    
    st.markdown("### ⚙️ Framework")
    st.write("TensorFlow / Keras")
    
    st.markdown("### 💻 Linguagem")
    st.write("Python")
    
    st.markdown("### 📂 Classes")
    st.write("• Normal\n• Buraco")

# ===========================
# CABEÇALHO E BANNER
# ===========================
banner_path = os.path.join("assets", "banner.png")
if os.path.exists(banner_path):
    st.image(banner_path, use_container_width=True)

st.title("🛣️ Detecção de Buracos em Pavimentos")
st.markdown(
    "Este sistema utiliza Inteligência Artificial para identificar automaticamente "
    "se uma imagem do pavimento apresenta buracos ou se está em condições normais."
)

# Criando abas para organizar o layout
aba_analise, aba_info = st.tabs(["🔍 Análise de Imagem", "🧠 Informações do Modelo"])

# ===========================
# ABA 1: ANÁLISE
# ===========================
with aba_analise:
    arquivo = st.file_uploader(
        "📤 Escolha uma imagem (JPG, JPEG ou PNG)", 
        type=["jpg", "jpeg", "png"]
    )

    if arquivo is None:
        st.info("👈 Envie uma imagem para iniciar a análise.")
    else:
        imagem = Image.open(arquivo).convert("RGB")
        largura, altura = imagem.size
        
        # Dividindo a tela em duas colunas (Imagem na esquerda, Resultados na direita)
        col_img, col_res = st.columns([1, 1], gap="large")
        
        with col_img:
            st.image(imagem, caption="Imagem carregada", use_container_width=True)
            c1, c2 = st.columns(2)
            c1.metric("Largura", f"{largura}px")
            c2.metric("Altura", f"{altura}px")

        with col_res:
            st.subheader("Painel de Controle")
            analisar_btn = st.button("🔍 Analisar Imagem", use_container_width=True, type="primary")
            
            if analisar_btn:
                if modelo is None:
                    st.error("Erro: Arquivo 'modelo_potholes.h5' não encontrado.")
                else:
                    inicio = time.time()

                    # Lógica original preservada
                    img_resized = imagem.resize((224, 224))
                    img_array = np.array(img_resized).astype(np.float32)
                    img_array = preprocess_input(img_array)
                    img_array = np.expand_dims(img_array, axis=0)

                    with st.spinner("A IA está analisando os pixels..."):
                        pred = float(modelo.predict(img_array, verbose=0)[0][0])
                        time.sleep(0.3) # Leve pausa para efeito visual

                    fim = time.time()
                    tempo_exec = fim - inicio

                    # Classificação
                    if pred > 0.5:
                        classe = "Buraco"
                        confianca = pred
                        prob_buraco, prob_normal = pred, 1 - pred
                        st.error("### ⚠ Atenção: Buraco detectado!")
                        st.toast("Análise concluída: Buraco encontrado na via.", icon="🚨")
                    else:
                        classe = "Normal"
                        confianca = 1 - pred
                        prob_buraco, prob_normal = pred, 1 - pred
                        st.success("### ✅ Pavimento em boas condições.")
                        st.toast("Análise concluída: Pavimento normal.", icon="✅")
                        st.balloons() # Efeito visual divertido de sucesso

                    st.divider()

                    # Barras de Progresso Embutidas (novo recurso do Streamlit)
                    st.subheader("📈 Probabilidades")
                    st.write("🕳️ **Buraco**")
                    st.progress(float(prob_buraco), text=f"{prob_buraco*100:.2f}%")
                    
                    st.write("🛣️ **Normal**")
                    st.progress(float(prob_normal), text=f"{prob_normal*100:.2f}%")
                    
                    st.divider()

                    # Resumo da Análise
                    st.subheader("📊 Resumo da Execução")
                    r1, r2, r3 = st.columns(3)
                    r1.metric("Classe", classe)
                    r2.metric("Confiança", f"{confianca*100:.2f}%")
                    r3.metric("Tempo", f"{tempo_exec:.3f} s")
                    
                    # ALGO LEGAL: Botão de Download do Relatório
                    st.write("")
                    relatorio = (
                        f"RELATÓRIO DE ANÁLISE DE PAVIMENTO - UFOPA\n"
                        f"=========================================\n"
                        f"Data da análise: {time.strftime('%d/%m/%Y %H:%M')}\n"
                        f"Dimensões da imagem: {largura}x{altura}px\n"
                        f"Diagnóstico Final: {classe}\n"
                        f"Grau de Confiança: {confianca*100:.2f}%\n"
                        f"Tempo de Inferência: {tempo_exec:.3f} segundos\n"
                        f"Probabilidade de Buraco: {prob_buraco*100:.2f}%\n"
                        f"Probabilidade Normal: {prob_normal*100:.2f}%\n"
                    )
                    
                    st.download_button(
                        label="📥 Baixar Relatório Técnico (.txt)",
                        data=relatorio,
                        file_name=f"relatorio_{classe.lower()}_{int(time.time())}.txt",
                        mime="text/plain",
                        use_container_width=True
                    )

# ===========================
# ABA 2: INFORMAÇÕES
# ===========================
with aba_info:
    st.subheader("📋 Especificações Técnicas do Modelo")
    
    col_info1, col_info2 = st.columns(2)
    with col_info1:
        st.info("""
        **Arquitetura e Treinamento**
        - **Rede Neural:** EfficientNetB0
        - **Técnica:** Transfer Learning
        - **Framework:** TensorFlow / Keras
        - **Tarefa:** Classificação Binária (Visão Computacional)
        """)

    with col_info2:
        st.info("""
        **Parâmetros de Entrada e Saída**
        - **Formato de cor:** RGB
        - **Resolução de entrada:** 224 × 224 pixels
        - **Pré-processamento:** `preprocess_input()`
        - **Função de Ativação:** Sigmoid (Limiar 0.5)
        """)

# ===========================
# RODAPÉ
# ===========================
st.divider()

# Centralização via HTML/CSS seguro para melhor formatação
st.markdown("""
<div style="text-align: center;">
    <h3>🛣️ Sistema Inteligente para Classificação de Buracos em Pavimentos</h3>
    <p>Projeto desenvolvido para a disciplina de Inteligência Artificial.</p>
    <p><b>Universidade Federal do Oeste do Pará - UFOPA</b></p>
    <p><i>2026</i></p>
</div>
""", unsafe_allow_html=True)