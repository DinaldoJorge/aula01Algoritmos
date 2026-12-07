import streamlit as st
import pandas as pd

# =====================================================
# CONFIGURAÇÃO
# =====================================================

st.set_page_config(
    page_title="Sistema de Análise de Notas",
    page_icon="📊",
    layout="wide"
)

# =====================================================
# ESTILO
# =====================================================

st.markdown("""
<style>
    .stApp {
        background-color: #101827;
        color: white;
    }

    h1, h2, h3 {
        color: #00d2d0;
    }

    div[data-testid="stMetric"] {
        background-color: #1c2b42;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #00a5dc;
    }

    .stButton button {
        background-color: #008fc7;
        color: white;
        border-radius: 8px;
        border: none;
    }
</style>
""", unsafe_allow_html=True)

# =====================================================
# CABEÇALHO
# =====================================================

st.title("📊 SISTEMA DE ANÁLISE DE NOTAS")

st.subheader("Algoritmos: Vetores e Matrizes")

st.markdown("""
Aplicação prática desenvolvida em Python e Streamlit.

**Educação Profissional Técnica de Nível Médio**
""")

st.divider()

# =====================================================
# CONFIGURAÇÃO DA TURMA
# =====================================================

st.sidebar.header("⚙️ Configuração")

quantidade = st.sidebar.number_input(
    "Quantidade de estudantes",
    min_value=1,
    max_value=50,
    value=3,
    step=1
)

st.sidebar.info(
    "Cada estudante possui três avaliações."
)

# =====================================================
# DADOS INICIAIS
# =====================================================

dados_padrao = [
    ["Ana", 8.0, 7.0, 9.0],
    ["João", 6.0, 8.0, 7.0],
    ["Maria", 9.0, 10.0, 8.0]
]

dados = []

for i in range(quantidade):

    if i < len(dados_padrao):
        dados.append(dados_padrao[i].copy())

    else:
        dados.append([
            f"Estudante {i + 1}",
            0.0,
            0.0,
            0.0
        ])

df_inicial = pd.DataFrame(
    dados,
    columns=["Estudante", "AV1", "AV2", "AV3"]
)

# =====================================================
# CADASTRO DOS ESTUDANTES
# =====================================================

st.header("1. Cadastro dos estudantes")

st.write(
    "Informe os nomes e as notas das três avaliações."
)

df = st.data_editor(
    df_inicial,
    use_container_width=True,
    hide_index=True,
    num_rows="fixed",
    key=f"editor_{quantidade}",
    column_config={

        "Estudante": st.column_config.TextColumn(
            "Nome do estudante",
            required=True
        ),

        "AV1": st.column_config.NumberColumn(
            "Avaliação 1",
            min_value=0.0,
            max_value=10.0,
            step=0.5,
            format="%.1f"
        ),

        "AV2": st.column_config.NumberColumn(
            "Avaliação 2",
            min_value=0.0,
            max_value=10.0,
            step=0.5,
            format="%.1f"
        ),

        "AV3": st.column_config.NumberColumn(
            "Avaliação 3",
            min_value=0.0,
            max_value=10.0,
            step=0.5,
            format="%.1f"
        )
    }
)

# =====================================================
# VALIDAÇÃO DOS DADOS
# =====================================================

nomes = df["Estudante"].fillna("").astype(str).str.strip()

if not nomes.ne("").all():

    st.error("Preencha todos os nomes dos estudantes.")

    st.stop()

notas_df = df[["AV1", "AV2", "AV3"]].apply(
    pd.to_numeric,
    errors="coerce"
)

if notas_df.isna().any().any():

    st.error("Preencha todas as notas corretamente.")

    st.stop()

if ((notas_df < 0) | (notas_df > 10)).any().any():

    st.error("As notas devem estar entre 0 e 10.")

    st.stop()

# =====================================================
# CONVERSÃO PARA VETORES E MATRIZ
# =====================================================

nomes = nomes.tolist()

notas = notas_df.values.tolist()

# =====================================================
# PROCESSAMENTO DAS MÉDIAS
# =====================================================

medias = []

for i in range(len(notas)):

    soma = 0

    for j in range(len(notas[i])):

        soma += notas[i][j]

    media = soma / len(notas[i])

    medias.append(media)

# =====================================================
# ESTATÍSTICAS DA TURMA
# =====================================================

media_geral = sum(medias) / len(medias)

maior_media = max(medias)

menor_media = min(medias)

indice_maior = medias.index(maior_media)

indice_menor = medias.index(menor_media)

# =====================================================
# RESULTADOS GERAIS
# =====================================================

st.divider()

st.header("2. Resultados da turma")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Estudantes",
    len(nomes)
)

col2.metric(
    "Média geral",
    f"{media_geral:.2f}"
)

col3.metric(
    "Maior média",
    f"{maior_media:.2f}"
)

col4.metric(
    "Menor média",
    f"{menor_media:.2f}"
)

# =====================================================
# TABELA DE DESEMPENHO
# =====================================================

st.subheader("Desempenho individual")

resultados = []

for i in range(len(nomes)):

    situacao = (
        "Aprovado"
        if medias[i] >= 7
        else "Recuperação"
    )

    resultados.append({

        "Estudante": nomes[i],

        "AV1": notas[i][0],

        "AV2": notas[i][1],

        "AV3": notas[i][2],

        "Média": round(medias[i], 2),

        "Situação": situacao

    })

df_resultados = pd.DataFrame(resultados)

st.dataframe(
    df_resultados,
    use_container_width=True,
    hide_index=True
)

# =====================================================
# MAIOR E MENOR MÉDIA
# =====================================================

col1, col2 = st.columns(2)

with col1:

    st.success(
        f"🏆 Maior média: {nomes[indice_maior]} "
        f"({maior_media:.2f})"
    )

with col2:

    st.warning(
        f"📉 Menor média: {nomes[indice_menor]} "
        f"({menor_media:.2f})"
    )

# =====================================================
# GRÁFICO
# =====================================================

st.divider()

st.header("3. Gráfico de desempenho")

grafico = pd.DataFrame({

    "Estudante": nomes,

    "Média": medias

})

st.bar_chart(
    grafico,
    x="Estudante",
    y="Média"
)

# =====================================================
# VETORES
# =====================================================

st.divider()

st.header("4. Visualização dos vetores")

with st.expander("📌 Vetor de estudantes"):

    st.code(
        f"nomes = {nomes}",
        language="python"
    )

with st.expander("📌 Vetor de médias"):

    st.code(
        f"medias = {[round(m, 2) for m in medias]}",
        language="python"
    )

# =====================================================
# MATRIZ
# =====================================================

st.header("5. Visualização da matriz")

with st.expander("📌 Código da matriz"):

    st.code(
        f"notas = {notas}",
        language="python"
    )

st.subheader("Representação das notas")

df_matriz = pd.DataFrame(
    notas,
    index=nomes,
    columns=["AV1", "AV2", "AV3"]
)

st.dataframe(
    df_matriz,
    use_container_width=True
)

# =====================================================
# BUSCA LINEAR
# =====================================================

st.divider()

st.header("6. Busca linear de estudantes")

busca = st.text_input(
    "Digite o nome do estudante:"
)

if st.button("🔍 Pesquisar"):

    encontrado = False

    comparacoes = 0

    for i in range(len(nomes)):

        comparacoes += 1

        if nomes[i].lower() == busca.strip().lower():

            st.success(
                f"Estudante encontrado: {nomes[i]}"
            )

            st.write(
                f"Média: {medias[i]:.2f}"
            )

            st.write(
                f"Notas: {notas[i]}"
            )

            st.info(
                f"Comparações realizadas: {comparacoes}"
            )

            encontrado = True

            break

    if not encontrado:

        st.error("Estudante não encontrado.")

        st.info(
            f"Comparações realizadas: {comparacoes}"
        )

# =====================================================
# EXPLICAÇÃO DOS VETORES
# =====================================================

st.divider()

st.header("7. Como funciona o algoritmo?")

with st.expander("📌 Conceito de vetor"):

    st.write("""
    Um vetor armazena uma sequência de elementos.

    Neste programa:

    - nomes armazena os estudantes.
    - medias armazena as médias calculadas.

    O acesso aos elementos utiliza índices.
    """)

with st.expander("📌 Conceito de matriz"):

    st.write("""
    A matriz notas armazena as avaliações.

    Cada linha representa um estudante.

    Cada coluna representa uma avaliação.

    O acesso utiliza dois índices:

    matriz[linha][coluna]
    """)

with st.expander("📌 Estruturas de repetição"):

    st.code("""
for i in range(len(notas)):

    soma = 0

    for j in range(len(notas[i])):

        soma += notas[i][j]

    media = soma / len(notas[i])
    """)

    st.write("""
    O primeiro laço percorre os estudantes.

    O segundo laço percorre as avaliações de cada estudante.
    """)

with st.expander("📌 Complexidade dos algoritmos"):

    st.markdown("""
    **Acesso por índice: O(1)**

    Acesso direto a uma posição do vetor.

    **Busca linear: O(n)**

    No pior caso, verifica todos os elementos.

    **Percorrimento da matriz: O(m × n)**

    Percorre todas as linhas e colunas.
    """)

# =====================================================
# DESAFIO
# =====================================================

st.divider()

st.header("8. Desafio para os estudantes")

st.info("""
Uma instituição possui 100 estudantes e quatro avaliações
por estudante.

Responda:

1. Qual estrutura pode armazenar as notas?
2. Quantas linhas e colunas terá a matriz?
3. Quantos elementos serão armazenados?
4. Qual será a complexidade do percurso completo?
5. Como identificar o estudante com a maior média?
""")

# =====================================================
# RODAPÉ
# =====================================================

st.divider()

st.markdown("""
<center>

**IFRN — Educação Profissional Técnica de Nível Médio**

Algoritmos: Vetores e Matrizes

Desenvolvido com Python e Streamlit.

</center>
""", unsafe_allow_html=True)
