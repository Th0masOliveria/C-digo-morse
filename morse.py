codigo_morse = {
    "A": ".-",
    "B": "-...",
    "C": "-.-.",
    "D": "-..",
    "E": ".",
    "F": "..-.",
    "G": "--.",
    "H": "....",
    "I": "..",
    "J": ".---",
    "K": "-.-",
    "L": ".-..",
    "M": "--",
    "N": "-.",
    "O": "---",
    "P": ".--.",
    "Q": "--.-",
    "R": ".-.",
    "S": "...",
    "T": "-",
    "U": "..-",
    "V": "...-",
    "W": ".--",
    "X": "-..-",
    "Y": "-.--",
    "Z": "--..",
    "0": "-----",
    "1": ".----",
    "2": "..---",
    "3": "...--",
    "4": "....-",
    "5": ".....",
    "6": "-....",
    "7": "--...",
    "8": "---..",
    "9": "----."
}


def converter_para_morse(texto):
    texto = texto.upper()
    mensagem_morse = ""

    for letra in texto:
        if letra == " ":
            mensagem_morse = mensagem_morse + "/ "
        elif letra in codigo_morse:
            codigo = codigo_morse[letra]
            mensagem_morse = mensagem_morse + codigo + " "
        else:
            mensagem_morse = mensagem_morse + "? "

    return mensagem_morse


morse_para_texto = {}

for letra in codigo_morse:
    codigo = codigo_morse[letra]
    morse_para_texto[codigo] = letra


def decodificar_morse(mensagem_morse):
    partes = mensagem_morse.split()
    mensagem_texto = ""

    for codigo in partes:
        if codigo == "/":
            mensagem_texto = mensagem_texto + " "
        elif codigo in morse_para_texto:
            letra = morse_para_texto[codigo]
            mensagem_texto = mensagem_texto + letra
        else:
            mensagem_texto = mensagem_texto + "?"

    return mensagem_texto


print("=== Conversor de Código Morse ===")
print("1 - Converter texto para Morse")
print("2 - Decodificar Morse para texto")

opcao = input("Escolha uma opção: ")

if opcao == "1":
    mensagem = input("Digite a mensagem original: ")
    resultado = converter_para_morse(mensagem)

    print("Mensagem em Morse:")
    print(resultado)

elif opcao == "2":
    mensagem = input("Digite a mensagem em Morse: ")
    resultado = decodificar_morse(mensagem)

    print("Mensagem decodificada:")
    print(resultado)

else:
    print("Opção inválida.")