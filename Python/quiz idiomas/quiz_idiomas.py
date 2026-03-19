from wonderwords import RandomWord
from deep_translator import GoogleTranslator
import random

def jogar():
    print("\n⏳ Sorteando palavra e traduzindo na internet...")
    
    # 1. Gera uma palavra aleatória em inglês
    rw = RandomWord()
    palavra_ingles = rw.word()
    
    # 2. Traduz a palavra para Português (para te mostrar) e Francês
    tradutor_pt = GoogleTranslator(source='en', target='pt')
    tradutor_fr = GoogleTranslator(source='en', target='fr')
    
    palavra_portugues = tradutor_pt.translate(palavra_ingles)
    palavra_frances = tradutor_fr.translate(palavra_ingles)
    
    # Monta as opções da rodada
    opcoes = {
        "ingles": palavra_ingles,
        "frances": palavra_frances
    }
    
    # 3. Inicia a interação com o usuário
    print(f"\n================================")
    print(f"A palavra da vez é: '{palavra_portugues.capitalize()}'")
    
    idioma_alvo = random.choice(["ingles", "frances"])
    resposta_correta = opcoes[idioma_alvo]
    
    print(f"Como se diz isso em {idioma_alvo.capitalize()}?")
    tentativa = input("Sua resposta: ").strip()
    
    # 4. Verifica o resultado
    if tentativa.lower() == resposta_correta.lower():
        print("✅ Correto! Mandou bem.")
    else:
        print(f"❌ Incorreto. A resposta certa era: {resposta_correta.capitalize()}")
    print(f"================================\n")

if __name__ == "__main__":
    print("=== 🌍 Quiz de Idiomas Infinito ===")
    while True:
        jogar()
        jogar_novamente = input("Deseja sortear outra palavra? (s/n): ").strip().lower()
        if jogar_novamente != 's':
            print("Até a próxima! Bons estudos.")
            break