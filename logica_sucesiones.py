"""
Módulo de lógica matemática para el Analizador de Sucesiones.

Contiene las funciones de validación, clasificación (aritmética, geométrica
o ninguna) y cálculo del término n-ésimo (a_n) y la suma de los primeros
n términos (S_n), completamente separadas de la interfaz gráfica.
"""

from decimal import Decimal, InvalidOperation, Overflow
from fractions import Fraction


def formatear_numero(valor: Fraction) -> str:
    """
    Convierte una fracción exacta a una representación legible.
    - Si es entero, devuelve el entero sin decimales.
    - Si es decimal exacto, devuelve el decimal sin ceros innecesarios.
    - Si es periódico, devuelve la fracción (si es corta) y su aproximación decimal.
    """
    if valor.denominator == 1:
        return str(valor.numerator)

    # Verificar si el denominador solo tiene factores primos 2 y 5 (decimal exacto)
    den = valor.denominator
    while den % 2 == 0:
        den //= 2
    while den % 5 == 0:
        den //= 5

    if den == 1:
        decimal_exacto = Decimal(valor.numerator) / Decimal(valor.denominator)
        # Normalizar y formatear sin notación científica innecesaria
        texto = format(decimal_exacto.normalize(), "f")
        if "." in texto:
            texto = texto.rstrip("0").rstrip(".")
        return texto

    # Decimal periódico: mostrar fracción y aproximación si es legible
    aprox = Decimal(valor.numerator) / Decimal(valor.denominator)
    aprox_str = f"{aprox:.4f}".rstrip("0").rstrip(".")
    if len(str(abs(valor.numerator))) <= 6 and len(str(valor.denominator)) <= 6:
        return f"{valor.numerator}/{valor.denominator} (≈ {aprox_str})"
    return aprox_str


def formatear_decimal(valor: Decimal) -> str:
    """Formatea un Decimal muy grande o aproximado de manera limpia."""
    texto = format(valor.normalize(), "g")
    return texto


def parsear_sucesion(texto_sucesion: str) -> list[Fraction]:
    """
    Convierte el texto ingresado en una lista de términos numéricos exactos.
    Permite números enteros, negativos y decimales separados por espacios
    (o comas como separador entre términos).
    """
    if not texto_sucesion or not texto_sucesion.strip():
        raise ValueError("Debe ingresar al menos 3 términos para analizar la sucesión.")

    # Permitir separación por espacios o comas
    texto_limpio = texto_sucesion.replace(",", " ").strip()
    tokens = texto_limpio.split()

    if len(tokens) < 3:
        raise ValueError("Debe ingresar al menos 3 términos para analizar la sucesión.")

    terminos: list[Fraction] = []
    for token in tokens:
        try:
            numero_decimal = Decimal(token)
        except InvalidOperation as exc:
            raise ValueError(
                f"El valor '{token}' no es un número válido. "
                "Use solo números (positivos, negativos o decimales) separados por espacios."
            ) from exc

        if not numero_decimal.is_finite():
            raise ValueError(f"El valor '{token}' no es un número válido.")

        terminos.append(Fraction(numero_decimal))

    return terminos


def validar_n(texto_n: str) -> int:
    """
    Valida que el valor de n sea un número entero mayor o igual que 1.
    """
    if not texto_n or not texto_n.strip():
        raise ValueError("Debe ingresar un valor para n.")

    texto_limpio = texto_n.strip()
    try:
        n_decimal = Decimal(texto_limpio)
    except InvalidOperation as exc:
        raise ValueError("El valor de n debe ser un número entero mayor o igual que 1.") from exc

    if not n_decimal.is_finite() or n_decimal != int(n_decimal):
        raise ValueError("El valor de n debe ser un número entero (sin decimales).")

    n = int(n_decimal)
    if n < 1:
        raise ValueError("El valor de n no puede ser menor que 1.")

    return n


def es_aritmetica(terminos: list[Fraction]) -> tuple[bool, Fraction | None]:
    """
    Verifica si la sucesión es aritmética.
    Retorna (True, d) si es aritmética, o (False, None) en caso contrario.
    Si la sucesión es constante, la clasifica como aritmética con d = 0.
    """
    d = terminos[1] - terminos[0]
    for i in range(1, len(terminos) - 1):
        if terminos[i + 1] - terminos[i] != d:
            return False, None
    return True, d


def es_geometrica(terminos: list[Fraction]) -> tuple[bool, Fraction | None]:
    """
    Verifica si la sucesión es geométrica.
    Valida que ningún término sea cero para aplicar el criterio de razón constante.
    Retorna (True, r) si es geométrica, o (False, None) en caso contrario.
    """
    if any(t == 0 for t in terminos):
        return False, None

    r = terminos[1] / terminos[0]
    for i in range(1, len(terminos) - 1):
        if terminos[i + 1] / terminos[i] != r:
            return False, None
    return True, r


def calcular_aritmetica(a_1: Fraction, d: Fraction, n: int) -> tuple[Fraction, Fraction]:
    """
    Calcula a_n y S_n para una progresión aritmética:
      a_n = a_1 + (n - 1) * d
      S_n = n * (a_1 + a_n) / 2
    """
    a_n = a_1 + (n - 1) * d
    s_n = Fraction(n) * (a_1 + a_n) / 2
    return a_n, s_n


def calcular_geometrica(a_1: Fraction, r: Fraction, n: int) -> tuple[str, str]:
    """
    Calcula a_n y S_n para una progresión geométrica y los retorna formateados:
      a_n = a_1 * r^(n - 1)
      S_n = a_1 * (1 - r^n) / (1 - r)   cuando r != 1
      S_n = n * a_1                     cuando r == 1
    """
    # Para exponentes moderados usamos aritmética exacta con Fraction
    if n <= 500 or r in (1, -1):
        a_n = a_1 * (r ** (n - 1))
        if r == 1:
            s_n = Fraction(n) * a_1
        else:
            s_n = a_1 * (1 - (r ** n)) / (1 - r)
        return formatear_numero(a_n), formatear_numero(s_n)

    # Para n muy grandes usamos Decimal para evitar demoras o desbordamiento de memoria
    try:
        a_1_dec = Decimal(a_1.numerator) / Decimal(a_1.denominator)
        r_dec = Decimal(r.numerator) / Decimal(r.denominator)
        a_n_dec = a_1_dec * (r_dec ** (n - 1))
        s_n_dec = a_1_dec * (Decimal(1) - (r_dec ** n)) / (Decimal(1) - r_dec)
        return formatear_decimal(a_n_dec), formatear_decimal(s_n_dec)
    except Overflow as exc:
        raise ValueError(
            "El valor calculado es demasiado grande para representarse con este valor de n."
        ) from exc


def analizar_sucesion(texto_sucesion: str, texto_n: str) -> dict:
    """
    Analiza la sucesión ingresada y calcula sus resultados principales.

    Retorna un diccionario con:
      - 'tipo': 'Aritmética', 'Geométrica' o 'Ninguna'
      - 'n': int
      - 'parametro_nombre': 'Diferencia' o 'Razón' (si aplica)
      - 'parametro_simbolo': 'd' o 'r' (si aplica)
      - 'parametro_valor': str (si aplica)
      - 'a_n': str (si aplica)
      - 's_n': str (si aplica)
      - 'mensaje': str (cuando no es aritmética ni geométrica)
    """
    terminos = parsear_sucesion(texto_sucesion)
    n = validar_n(texto_n)
    a_1 = terminos[0]

    # Se evalúa primero aritmética; así toda sucesión constante se clasifica
    # automáticamente como aritmética con d = 0.
    aritmetica, d = es_aritmetica(terminos)
    if aritmetica and d is not None:
        a_n, s_n = calcular_aritmetica(a_1, d, n)
        return {
            "tipo": "Aritmética",
            "n": n,
            "parametro_nombre": "Diferencia",
            "parametro_simbolo": "d",
            "parametro_valor": formatear_numero(d),
            "a_n": formatear_numero(a_n),
            "s_n": formatear_numero(s_n),
        }

    geometrica, r = es_geometrica(terminos)
    if geometrica and r is not None:
        a_n_str, s_n_str = calcular_geometrica(a_1, r, n)
        return {
            "tipo": "Geométrica",
            "n": n,
            "parametro_nombre": "Razón",
            "parametro_simbolo": "r",
            "parametro_valor": formatear_numero(r),
            "a_n": a_n_str,
            "s_n": s_n_str,
        }

    return {
        "tipo": "Ninguna",
        "n": n,
        "mensaje": "No es aritmética ni geométrica",
    }
