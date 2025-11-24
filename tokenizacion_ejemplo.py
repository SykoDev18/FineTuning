# Instalar NLTK (solo la primera vez)
# pip install nltk

import nltk
from nltk.tokenize import word_tokenize

# Descargar recursos necesarios (punkt_tab es requerido por las versiones recientes de NLTK)
nltk.download('punkt')
nltk.download('punkt_tab')

# Texto de ejemplo
texto = "Los estudiantes aprenden programación con entusiasmo."

# Tokenización
tokens = word_tokenize(texto)

print("Tokens:", tokens)
