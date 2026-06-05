import streamlit as st
import pandas as pd

# Configuração da página
st.set_page_config(page_title="Calculadora de VO2 Máx", page_icon="🫁", layout="centered")

st.title("🫁 Calculadora de VO2 Máximo")
st.subheader("Aferição de capacidade física por desempenho")

# --- ENTRADA DE DADOS ---
st.markdown("### Insira os dados da sua corrida recente:")

col1, col2 = st.columns(2)

with col1:
    distancia = st.number_input("Distância percorrida (em metros)", min_value=500.0, max_value=50000.0, value=2000.0, step=100.0)
    tempo_minutos = st.number_input("Tempo total (em minutos)", min_value=1.0, max_value=300.0, value=10.0, step=0.5)

# Cálculos automáticos de suporte
velocidade_kmh = (distancia / 1000) / (tempo_minutos / 60)
velocidade_m_min = distancia / tempo_minutos

with col2:
    # Exibe a velocidade calculada automaticamente para o usuário
    st.metric(label="Velocidade Média Calculada", value=f"{velocidade_kmh:.2f} km/h")
    
    # Cálculo do Pace (Ritmo)
    pace_decimal = tempo_minutos / (distancia / 1000)
    pace_min = int(pace_decimal)
    pace_seg = int((pace_decimal - pace_min) * 60)
    st.metric(label="Ritmo Médio (Pace)", value=f"{pace_min}:{pace_seg:02d} /km")

# --- BOTÃO DE CÁLCULO ---
if st.button("Calcular VO2 Máximo", type="primary"):
    
    # FÓRMULA DE BALKE (Para corrida em esteira/plano):
    # VO2 = O2 cost = 4.5 + (0.33 * velocidade em m/min)
    vo2_max = 4.5 + (0.33 * velocidade_m_min)
    
    st.markdown("---")
    st.success(f"### Seu VO2 Máx Estimado é: **{vo2_max:.1f} ml/kg/min**")
    
    # --- CLASSIFICAÇÃO DA CAPACIDADE FÍSICA ---
    st.markdown("#### Classificação do seu Condicionamento:")
    
    if vo2_max < 30:
        st.error("🚨 **Muito Fraco / Sedentário:** Recomendado focar em caminhadas e evolução gradual.")
    elif vo2_max < 38:
        st.warning("⚠️ **Fraco:** Seu sistema cardiovascular está trabalhando sob estresse. Continue treinando de forma leve.")
    elif vo2_max < 44:
        st.info("🔵 **Regular:** Boa base! Você já aguenta corridas contínuas.")
    elif vo2_max < 52:
        st.info("🟢 **Bom:** Condicionamento acima da média da população.")
    elif vo2_max < 60:
        st.success("🔥 **Excelente:** Nível de atleta amador competitivo.")
    else:
        st.success("🏆 **Elite / Excepcional:** Capacidade física comparável a atletas profissionais.")
        
    # Explicação técnica universal
    st.caption("Nota: O VO2 Máximo indica o volume máximo de oxigênio que seu corpo consegue consumir por minuto para cada quilo de peso corporal.")
