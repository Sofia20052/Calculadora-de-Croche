mao_obra = 2;

linha = float(input("Quantos reais de linha a gente gastou? "));

outros = float(input("Quantos reais de outros materiais a gente gastou? "));

tempo = float(input("Quanto tempo a gente gastou?(em minutos) "));

minutos = tempo/10;

preco = (minutos*mao_obra) + (linha + outros);