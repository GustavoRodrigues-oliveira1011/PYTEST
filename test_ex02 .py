import pytest

def calcular_desconto(valor, percentual):
  
    if percentual > 50:
        percentual = 50
        
    valor_desconto = valor * (percentual / 100)
    valor_final = valor - valor_desconto
    
    return valor_final

def test_calcular_desconto_comum_inteiros():
    # Arrange: 
    valor = 100
    percentual = 10
    valor_esperado = 90.0  # 100 - 10%
    
    # Act:
    resultado = calcular_desconto(valor, percentual)
    
    # Assert: Verificar se o resultado é igual ao esperado usando o comando assert
    assert resultado == valor_esperado

def test_calcular_desconto_limite_seguranca():
    # Arrange: 
    valor = 100
    percentual = 70  
    valor_esperado = 50.0  # 100 - 50%
    
    # Act: 
    resultado = calcular_desconto(valor, percentual)
    
    # Assert: 
    assert resultado == valor_esperado

def test_calcular_desconto_dizima_decimal():
    # Arrange:
    valor = 10.50
    percentual = 15
   
    valor_esperado = 8.925
    
    # Act: 
    resultado = calcular_desconto(valor, percentual)
    
    # Assert: 
    assert resultado == pytest.approx(valor_esperado)