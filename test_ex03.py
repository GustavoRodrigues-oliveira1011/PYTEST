import pytest


def cadastrar_senha(senha):
    
    if len(senha) < 8:
        raise ValueError("Senha muito curta")
    return True


def test_cadastrar_senha_sucesso():
    # Arrange: 
    senha_valida = "12345678" # Possui 8 caracteres
    
    # Act: 
    resultado = cadastrar_senha(senha_valida)
    
    # Assert: 
    assert resultado is True


def test_cadastrar_senha_excecao():
    # Arrange: 
    senha_invalida = "123"
    
    with pytest.raises(ValueError):
        
        # Act: Executar a função a ser testada
        # Se a função NÃO levantar o erro, o teste falha.
        cadastrar_senha(senha_invalida)


# 3. Desafio Extra (Garantir que a mensagem do erro está correta)
def test_cadastrar_senha_excecao_mensagem():
    # Arrange: Preparar o dado de entrada e a mensagem exata que esperamos
    senha_invalida = "123"
    mensagem_esperada = "Senha muito curta"
    
    # Act: Executar a função a ser testada dentro do capturador de exceções
    with pytest.raises(ValueError) as exc_info:
        cadastrar_senha(senha_invalida)
        
    # Assert: Verificar se a mensagem contida no erro gerado é igual à esperada
    assert str(exc_info.value) == mensagem_esperada