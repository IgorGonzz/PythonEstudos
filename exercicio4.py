def determinar_quadrante():
  
    
    try:
        x = float(input("Digite a coordenada x do ponto: "))
        y = float(input("Digite a coordenada y do ponto: "))

        if x > 0 and y > 0:
            print(f"\nO ponto ({x}, {y}) está no Primeiro Quadrante.")
            
        elif x < 0 and y > 0:
            print(f"\nO ponto ({x}, {y}) está no Segundo Quadrante.")
            
        elif x < 0 and y < 0:
            print(f"\nO ponto ({x}, {y}) está no Terceiro Quadrante.")
            
        elif x > 0 and y < 0:
            print(f"\nO ponto ({x}, {y}) está no Quarto Quadrante.")
            
        else:
            if x == 0 and y == 0:
                print(f"\nO ponto ({x}, {y}) está na Origem.")
            elif x == 0:
                print(f"\nO ponto ({x}, {y}) está sobre o eixo Y.")
            elif y == 0:
                print(f"\nO ponto ({x}, {y}) está sobre o eixo X.")

    except ValueError:
        print("\nErro: Por favor, digite apenas valores numéricos para as coordenadas.")

if __name__ == "__main__":
    determinar_quadrante()