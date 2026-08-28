import hashlib
import secrets
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SAL = secrets.token_hex(8)


def anonimizar(valor: str) -> str:
    return hashlib.sha256(f"{SAL}:{valor}".encode()).hexdigest()[:8]


RESPOSTAS_EXEMPLO = [
    {"nome": "Maria Silva", "email": "maria@ong.org", "telefone": "11999990001", "perfil": "ONG", "cidade": "São Paulo", "causa_interesse": "Educação", "usa_tecnologia": "Não", "nota_interesse_app": 5},
    {"nome": "João Souza", "email": "joao@email.com", "telefone": "11999990002", "perfil": "Voluntário", "cidade": "São Paulo", "causa_interesse": "Meio ambiente", "usa_tecnologia": "Sim", "nota_interesse_app": 4},
    {"nome": "Ana Lima", "email": "ana@empresa.com", "telefone": "11999990003", "perfil": "Empresa", "cidade": "Campinas", "causa_interesse": "Educação", "usa_tecnologia": "Sim", "nota_interesse_app": 5},
    {"nome": "Carlos Reis", "email": "carlos@ong2.org", "telefone": "11999990004", "perfil": "ONG", "cidade": "Rio de Janeiro", "causa_interesse": "Saúde", "usa_tecnologia": "Não", "nota_interesse_app": 4},
    {"nome": "Beatriz Nunes", "email": "bia@email.com", "telefone": "11999990005", "perfil": "Voluntário", "cidade": "São Paulo", "causa_interesse": "Assistência social", "usa_tecnologia": "Sim", "nota_interesse_app": 5},
    {"nome": "Pedro Alves", "email": "pedro@ong3.org", "telefone": "11999990006", "perfil": "ONG", "cidade": "Belo Horizonte", "causa_interesse": "Meio ambiente", "usa_tecnologia": "Não", "nota_interesse_app": 3},
    {"nome": "Fernanda Costa", "email": "fe@email.com", "telefone": "11999990007", "perfil": "Voluntário", "cidade": "Campinas", "causa_interesse": "Educação", "usa_tecnologia": "Sim", "nota_interesse_app": 4},
    {"nome": "Rafael Dias", "email": "rafael@empresa2.com", "telefone": "11999990008", "perfil": "Empresa", "cidade": "São Paulo", "causa_interesse": "Meio ambiente", "usa_tecnologia": "Sim", "nota_interesse_app": 5},
    {"nome": "Juliana Melo", "email": "ju@ong4.org", "telefone": "11999990009", "perfil": "ONG", "cidade": "São Paulo", "causa_interesse": "Saúde", "usa_tecnologia": "Não", "nota_interesse_app": 4},
    {"nome": "Lucas Prado", "email": "lucas@email.com", "telefone": "11999990010", "perfil": "Voluntário", "cidade": "Rio de Janeiro", "causa_interesse": "Educação", "usa_tecnologia": "Sim", "nota_interesse_app": 5},
    {"nome": "Camila Rocha", "email": "camila@ong5.org", "telefone": "11999990011", "perfil": "ONG", "cidade": "Campinas", "causa_interesse": "Assistência social", "usa_tecnologia": "Não", "nota_interesse_app": 3},
    {"nome": "Thiago Farias", "email": "thiago@empresa3.com", "telefone": "11999990012", "perfil": "Empresa", "cidade": "Belo Horizonte", "causa_interesse": "Saúde", "usa_tecnologia": "Sim", "nota_interesse_app": 4},
]


def main():
    try:
        df = pd.read_csv("respostas.csv")
        print("Lendo respostas.csv...")
    except FileNotFoundError:
        print("respostas.csv não encontrado — usando 12 respostas de exemplo.")
        df = pd.DataFrame(RESPOSTAS_EXEMPLO)

    df["id_participante"] = [anonimizar(f"{n}{e}{t}") for n, e, t in zip(df["nome"], df["email"], df["telefone"])]
    df_anonimo = df.drop(columns=["nome", "email", "telefone"])
    df_anonimo = df_anonimo[["id_participante"] + [c for c in df_anonimo.columns if c != "id_participante"]]

    df_anonimo.to_csv("respostas_anonimizadas.csv", index=False)
    print(f"\n{len(df_anonimo)} respostas anonimizadas salvas em respostas_anonimizadas.csv")
    print("(nome, e-mail e telefone não aparecem mais em nenhuma linha)\n")

    print("=== Perfil dos participantes ===")
    print(df_anonimo["perfil"].value_counts().to_string())

    print("\n=== Causa de maior interesse ===")
    print(df_anonimo["causa_interesse"].value_counts().to_string())

    pct_usa_tec = (df_anonimo["usa_tecnologia"] == "Sim").mean() * 100
    print(f"\n=== Uso de tecnologia digital hoje ===\n{pct_usa_tec:.0f}% já usam alguma ferramenta digital")

    media_interesse = df_anonimo["nota_interesse_app"].mean()
    print(f"\n=== Interesse num app como o Aviva (nota de 1 a 5) ===\nMédia: {media_interesse:.1f}")

    plt.figure(figsize=(5, 4))
    df_anonimo["perfil"].value_counts().plot(kind="bar", color="#0B6E4F")
    plt.title("Participantes por perfil")
    plt.ylabel("Quantidade")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("grafico_perfil.png")
    plt.close()

    plt.figure(figsize=(5, 4))
    df_anonimo["causa_interesse"].value_counts().plot(kind="barh", color="#1B3358")
    plt.title("Causas de maior interesse")
    plt.xlabel("Quantidade de respostas")
    plt.tight_layout()
    plt.savefig("grafico_causas.png")
    plt.close()

    print("\nGráficos salvos: grafico_perfil.png, grafico_causas.png")


if __name__ == "__main__":
    main()