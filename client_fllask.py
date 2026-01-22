import requests
import json

url = 'http://127.0.0.1:5000/predict'

dados_novo_usuario = {
    "idade": 25,
    "genero": "M",
    "nivel_escolaridade": "Ensino Superior",
    "afinidade_tecnologica": "Alta",
    "horas_estudo_semana": 10,
    "missoes_completas": 15,
    "utilizou_ia_assistente": "Sim",
    "taxa_acertos_quizzes": 85,
    "soft_skill_foco": "Comunicação",
    "hard_skill_foco": "Programação",
    "tempo_total_plataforma": 120
}

print(f"📤 Enviando dados para {url}...")

try:
    response = requests.post(url, json=dados_novo_usuario)

    if response.status_code == 200:
        resultado = response.json()
        print("\n✅ Previsão Recebida com Sucesso!")
        print("="*40)
        print(f"🔹 Perfil Identificado: {resultado['previsao_perfil']} (Cluster {resultado['cluster_id']})")
        print(f"🔹 Pontuação Prevista:  {resultado['previsao_pontuacao']}")
        print(f"🔹 Engajamento Previsto: {'Sim' if resultado['previsao_engajamento'] == 1 else 'Não'}")
        print("="*40)
        print("\nJSON Bruto:", resultado)
    else:
        print(f"❌ Erro {response.status_code}: {response.text}")

except Exception as e:
    print(f"❌ Falha na conexão: {str(e)}")