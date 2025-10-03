# Dicionário com linguagens e seus atributos
linguagens = {
    "Java": {"desempenho": 85, "facilidade": 65, "popularidade": 80},
    "Python": {"desempenho": 70, "facilidade": 95, "popularidade": 90},
    "C": {"desempenho": 95, "facilidade": 40, "popularidade": 60},
    "JavaScript": {"desempenho": 75, "facilidade": 85, "popularidade": 95},
    "Rust": {"desempenho": 90, "facilidade": 55, "popularidade": 50}
}

# Função para calcular média dos atributos
def calcular_media(atributos):
    return sum(atributos.values()) / len(atributos)

# 1. Calcular a média de cada linguagem
medias = {}
for linguagem, atributos in linguagens.items():
    media = calcular_media(atributos)
    medias[linguagem] = media

# 2. Encontrar o Super Trunfo (maior média)
super_trunfo_valor = max(medias.values())
super_trunfo = [ling for ling, media in medias.items() if media == super_trunfo_valor]

# 3. Linguagem com maior desempenho e menor popularidade
maior_desempenho = -1
menor_popularidade = 101
linguagem_ideal = ""

for linguagem, atributos in linguagens.items():
    if atributos["desempenho"] > maior_desempenho and atributos["popularidade"] < menor_popularidade:
        maior_desempenho = atributos["desempenho"]
        menor_popularidade = atributos["popularidade"]
        linguagem_ideal = linguagem

# 4. Quem vence no critério "facilidade"
facilidade_vencedor = max(linguagens, key=lambda x: linguagens[x]["facilidade"])

# ==== RESULTADOS ====
print("Média de cada linguagem:")
for linguagem, media in medias.items():
    print(f"{linguagem}: {media:.2f}")

print("\n🃏 Super Trunfo:", ", ".join(super_trunfo))
print("🚀 Linguagem com maior desempenho e menor popularidade:", linguagem_ideal)
print("🎓 Vencedor em Facilidade de Aprendizado:", facilidade_vencedor)
