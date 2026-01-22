from flask import Flask, request, jsonify
import pandas as pd
import joblib
import numpy as np
import traceback

app = Flask(__name__)

# 1. CARREGAR MODELOS E SCALER

print("Carregando modelos...")
try:
    modelo_regressao = joblib.load("modelo_regressao.pkl")
    modelo_classificacao = joblib.load("modelo_classificacao.pkl")
    modelo_cluster = joblib.load("modelo_clusterizacao.pkl")
    scaler = joblib.load("scaler.pkl")
    label_encoders = joblib.load("label_encoders.pkl")

    print("Modelos carregados com sucesso!")
except Exception as e:
    print("Erro ao carregar modelos:", e)


# 2. FUNÇÃO DE PRÉ-PROCESSAMENTO

FEATURES = [
    "idade", 
    "genero", 
    "nivel_escolaridade", 
    "afinidade_tecnologica",
    "horas_estudo_semana", 
    "missoes_completas", 
    "utilizou_ia_assistente",
    "taxa_acertos_quizzes", 
    "soft_skill_foco", 
    "hard_skill_foco",
    "tempo_total_plataforma"
]

NOMES_CLUSTERS = {
    0: "Perfil Iniciante / Casual",
    1: "Perfil Dedicado / Hardcore",
    2: "Perfil Moderado / Em Evolução"
}

def preprocess_input(data_dict):

    df_input = pd.DataFrame([data_dict])
    
    for col, le in label_encoders.items():
        if col in df_input.columns:
            valor = df_input[col][0]
            if valor in le.classes_:
                df_input[col] = le.transform(df_input[col])
            else:
                df_input[col] = 0 
                
    df_input = df_input[FEATURES]
    
    return df_input

# 3. ROTA

@app.route('/predict', methods=['POST'])
def predict():
    try:
        dados = request.get_json()
        
        df_pronto = preprocess_input(dados)
        
        entrada_scaled = scaler.transform(df_pronto)
        
        entrada_normal = df_pronto.values

        # 1. Previsão Regressão (Pontuação)
        pred_nota = modelo_regressao.predict(entrada_scaled)[0]
        
        # 2. Previsão Classificação (Engajamento)
        pred_engaja = modelo_classificacao.predict(entrada_normal)[0]
        
        # 3. Previsão Clusterização (Perfil)
        cluster_id = modelo_cluster.predict(entrada_scaled)[0]
        nome_cluster = NOMES_CLUSTERS.get(cluster_id, f"Grupo {cluster_id}")

        return jsonify({
            "previsao_pontuacao": round(pred_nota, 2),
            "previsao_engajamento": int(pred_engaja),
            "previsao_perfil": nome_cluster,
            "cluster_id": int(cluster_id)
        })

    except Exception as e:
        return jsonify({"erro": str(e)}), 500

# 5. INICIAR SERVIDOR


if __name__ == "__main__":
    print("🚀 API Flask iniciando em http://127.0.0.1:5000 ...")
    app.run(debug=False)