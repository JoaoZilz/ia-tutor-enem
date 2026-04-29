def tutor_enem(pergunta):
    pergunta = pergunta.lower()
    
    if "matematica" in pergunta:
        return "1.Funções (1º e 2º grau)\n2.Porcentagem e matemática financeira\n3.Estatística(gráficos e média)\n4.Geometria (área, volume)\n5.Razões trigonométricas"
    
    elif "geografia" in pergunta:
        return "1.Globalização\n2.Clima\n3.Urbanização\n4.Geopolítica\n5.Questões ambientais"
    
    elif "redacao" in pergunta:
        return "1.Estrutura dissertativa\n2.Argumentação\n3.Coesão e coerência\n4.Proposta de intervenção\n5.Temas sociais (educação, tecnologia, desigualdade)"

    elif "portugues" in pergunta:
      return "1.Interpretação de texto\n2.Figuras de linguagem\n3.Gêneros textuais\n4.Funções da linguagem\n5.Literatura (movimentos literários)"
    
    elif "historia" in pergunta:
      return "1.Brasil Colônia\n2.Era Vargas\n3.Ditadura Militar\n4.Revolução Industrial\n5.Guerras Mundiais"

    elif "biologia" in pergunta:
      return "1.Ecologia\n2.Genética\n3.Evolução\n4.Citologia (célula)\n5.Fisiologia humana"

    elif "fisica" in pergunta:
      return "1.Cinemática (movimento)\n2.Energia e trabalho\n3.Eletricidade (circuitos)\n4.Ondas\n5.Termologia"
    
    elif "quimica" in pergunta:
      return "1.Estequiometria\n2.Ligações químicas\n3.pH e soluções\n4.Química orgânica\n5.Eletroquímica"

    else:
        return "Ainda estou aprendendo! Tente outra pergunta."

while True:
    pergunta = input("Pergunte algo sobre o ENEM: ")
    print(tutor_enem(pergunta))
    print("Deseja continuar com as perguntas? (Sim/Não)")
    continuar = str(input())
    continuar = continuar.lower()

    if continuar != "sim":
      break
