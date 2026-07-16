import sqlite3

conn = sqlite3.connect("clientes.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    status TEXT NOT NULL,
    plano TEXT NOT NULL,
    cidade TEXT NOT NULL,
    segmento TEXT NOT NULL
)
""")

clientes = [
    ("Alfa Industrial", "Ativo", "Enterprise", "São Paulo", "Indústria"),
    ("Beta Logística", "Ativo", "Professional", "Campinas", "Logística"),
    ("Gamma Energia", "Ativo", "Enterprise", "Rio de Janeiro", "Energia"),
    ("Delta Mineração", "Suspenso", "Professional", "Belo Horizonte", "Mineração"),
    ("Epsilon Transportes", "Ativo", "Basic", "Curitiba", "Transporte"),
    ("Zeta Construções", "Ativo", "Professional", "Salvador", "Construção"),
    ("Eta Agronegócio", "Ativo", "Enterprise", "Goiânia", "Agronegócio"),
    ("Theta Metalúrgica", "Inativo", "Basic", "Joinville", "Indústria"),
    ("Iota Engenharia", "Ativo", "Professional", "Fortaleza", "Engenharia"),
    ("Kappa Solutions", "Ativo", "Enterprise", "São Paulo", "Tecnologia"),
    ("Lambda Industrial", "Ativo", "Enterprise", "Sorocaba", "Indústria"),
    ("Mu Energia", "Ativo", "Professional", "Vitória", "Energia"),
    ("Nu Equipamentos", "Suspenso", "Basic", "Ribeirão Preto", "Equipamentos"),
    ("Xi Automação", "Ativo", "Professional", "São José dos Campos", "Automação"),
    ("Omicron Serviços", "Ativo", "Basic", "Londrina", "Serviços"),
    ("Pi Sistemas", "Ativo", "Enterprise", "São Paulo", "Tecnologia"),
    ("Rho Log", "Ativo", "Professional", "Santos", "Logística"),
    ("Sigma Oil", "Ativo", "Enterprise", "Macaé", "Petróleo"),
    ("Tau Foods", "Ativo", "Professional", "Recife", "Alimentos"),
    ("Upsilon Pharma", "Ativo", "Enterprise", "Campinas", "Farmacêutica"),
    ("Phi Transportes", "Suspenso", "Basic", "Porto Alegre", "Transporte"),
    ("Chi Industrial", "Ativo", "Professional", "Caxias do Sul", "Indústria"),
    ("Psi Engenharia", "Ativo", "Enterprise", "Brasília", "Engenharia"),
    ("Omega Tecnologia", "Ativo", "Enterprise", "Florianópolis", "Tecnologia"),
    ("Atlas Equipamentos", "Ativo", "Professional", "Manaus", "Equipamentos"),
    ("Titan Logística", "Ativo", "Enterprise", "Guarulhos", "Logística"),
    ("Vertex Automação", "Inativo", "Basic", "Maringá", "Automação"),
    ("Nexus Industrial", "Ativo", "Professional", "Piracicaba", "Indústria"),
    ("Prime Energia", "Ativo", "Enterprise", "Rio de Janeiro", "Energia"),
    ("Core Solutions", "Ativo", "Professional", "São Paulo", "Tecnologia")
]

cursor.executemany("""
INSERT INTO clientes
(nome, status, plano, cidade, segmento)
VALUES (?, ?, ?, ?, ?)
""", clientes)

conn.commit()
conn.close()

print("30 clientes cadastrados com sucesso!")