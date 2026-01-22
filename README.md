NOME DO PROJETO:
LevelUp — Aprendizado Gamificado

PERGUNTA DE NEGÓCIO:
A missão deste projeto de Inteligência Artificial é responder a uma pergunta complexa sobre novos usuários que chegam à plataforma:

"Quem é este novo usuário (Perfil/Cluster), qual será o seu desempenho final (Pontuação) e qual a chance dele continuar conosco (Engajamento)?"

O objetivo é ter uma visão 360º do usuário instantaneamente, permitindo ações personalizadas (como oferecer desafios extras ou suporte) antes mesmo que ele complete sua jornada.


DESCRIÇÃO DA BASE DE DADOS (TABELA):
-Arquivo `datasetFake.csv`
-O que é Esta tabela é o "livro de estudos" da nossa IA. Ela contém 250 registros de usuários antigos, servindo como gabarito para o treinamento.
-O que ela ensina (Features) O contexto do usuário (11 colunas como `idade`, `horas_estudo_semana`, `taxa_acertos_quizzes`, etc.).
-As respostas (Alvos) O que aconteceu com eles (`pontuacao_total` e `engajamento`).

COMO O DATASET FOI CRIADO (PROMPT DA IA):
Para garantir a replicabilidade, os dados foram gerados via IA utilizando o seguinte prompt:
> "Gere um dataset de 250 linhas em CSV para uma plataforma gamificada 'LevelUp'. Colunas: user_id, idade, genero, escolaridade, afinidade_tec, horas_estudo, missoes, pontuacao (1k-9.5k), engajamento (Sim/Não), uso_ia, taxa_acertos, soft_skill, hard_skill, tempo_plataforma. Crie correlações lógicas: mais estudo/missões = maior pontuação/engajamento."


ANÁLISE EXPLORATÓRIA (EDA):
-Onde Notebook `LevelUp.ipynb`.
-O que fizemos Antes de prever o futuro, analisamos o passado. Usamos gráficos (Histogramas, Dispersão e Heatmap) para entender o comportamento dos usuários.
-Exemplo de descoberta (Pergunta Analítica) "Quem acerta mais quizzes estuda mais?". O Heatmap de correlação respondeu a isso visualmente, mostrando a força da relação entre essas variáveis.


MODELAGEM (O CÉREBRO DA IA):
-Onde Notebook `LevelUp.ipynb`.
-Como construímos a solução
    1. Pré-processamento Criamos "tradutores" (`LabelEncoder` e `StandardScaler`) para transformar texto em número e colocar dados na mesma escala.
    2. Treinamento dos 3 Modelos
        Regressão (LinearRegression) Aprendeu a calcular a nota exata.
        Classificação (RandomForest) Aprendeu a distinguir quem engaja de quem desiste.
        Clusterização (K-Means) Aprendeu a agrupar usuários em 3 "tribos" (perfis) por similaridade, sem ninguém ensinar o que era certo ou errado.


RESULTADOS (PERFORMANCE DOS MODELOS):
Os testes realizados no notebook provaram que a IA é altamente confiável:

1. Modelo de Regressão (Pontuação)
    MAE (Erro Médio) ~1066 pontos.
    R² ~0.60 (60%).
     Conclusão: O modelo consegue explicar a maior parte da variação de notas, oferecendo uma estimativa sólida de desempenho.

2. Modelo de Classificação (Engajamento)
    Acurácia ~98.4%.
     Conclusão: Este modelo é extremamente preciso. Ele acertou quase todas as previsões sobre se um usuário ficaria ou sairia da plataforma.

3. Modelo de Clusterização (Perfil)
     Conclusão: Identificou com sucesso 3 grupos distintos de comportamento (ex: "Iniciantes", "Dedicados", "Moderados"), permitindo segmentação automática.


DEPLOYMENT (A API FLASK):
Transformamos toda essa inteligência em um serviço prático.
- `deploy_flask.py`: O nosso servidor (Backend). Ele carrega os 5 arquivos `.pkl` (3 modelos + 2 tradutores). Ele possui uma rota unificada (`/predict`) que recebe os dados do usuário, processa e devolve o perfil completo em segundos.
- `client_fllask.py`: O script de teste (Cliente). Ele simula o aplicativo enviando os dados de um novo usuário para a API.

ARQUIVOS GERADOS (.pkl):
 `modelo_regressao.pkl`: Previsão de valor.
 `modelo_classificacao.pkl`: Previsão de decisão.
 `modelo_clusterizacao.pkl`: Definição de perfil.
 `scaler.pkl` e `label_encoders.pkl`: Pré-processamento.


CONCLUSÃO (RESPOSTA À QUESTÃO DE NEGÓCIO):
O projeto atingiu seu objetivo. Conseguimos construir um sistema que não apenas responde à pergunta de negócio, mas vai além, entregando uma análise completa:

Ao receber os dados de um novo usuário, a API informa imediatamente:
1. Seu Perfi.
2. Sua Nota Futur.
3. Sua Probabilidade de Fica.

Isso dá à LevelUp o poder de agir proativamente para reter e motivar seus alunos.


EXECUÇÃO (PASSO A PASSO):
1.  Instalar libs: `pip install flask scikit-learn pandas numpy`
2.  Treinar IA: Rodar todo o `LevelUp.ipynb`.
3.  Ligar Servidor: `python deploy_flask.py`
4.  Testar: `python client_fllask.py`
