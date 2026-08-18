

def pode_dirigir(idade):
    return idade >= 18


def test_pode_dirigir_maior_de_idade():
    # Arrange: Preparar o dado de entrada e o valor esperado
    idade = 20
    
    # Act: Executar a função a ser testada
    resultado = pode_dirigir(idade)
    
    # Assert: Verificar se o resultado é igual ao esperado
    assert resultado is True

def test_nao_pode_dirigir_menor_de_idade():
    # Arrange: Preparar o dado de entrada e o valor esperado
    idade = 16
    
    # Act: Executar a função a ser testada
    resultado = pode_dirigir(idade)
    
    # Assert: Verificar se o resultado é igual ao esperado
    assert resultado is False


