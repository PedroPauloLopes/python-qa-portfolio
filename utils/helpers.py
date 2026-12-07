def saudacao_qa(nome):
    mensagem = f"Saudação, {nome}, Analista de Qualidade de Software"
    return mensagem 

resultado = saudacao_qa("Pedro")
print (resultado)

print("Até mais!")



nome_do_teste = "Teste"
quantidade_de_casos_de_teste = 45
taxa_de_sucesso = 97.8
teste_passou = True
print(type(nome_do_teste))
print(type(quantidade_de_casos_de_teste))
print(type(taxa_de_sucesso))
print(type(teste_passou))


status_texto = "404"
status_numero = int(status_texto)
print(status_numero == 404)


preco = float("19.90") + 5
print(str(preco))