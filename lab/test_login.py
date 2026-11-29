"""Valida o login de um modulo do laboratorio (banco em memoria, sem rede).
Uso: python lab/test_login.py app            (versao vulneravel)
     python lab/test_login.py app_corrigido  (versao corrigida)
Sai com codigo 0 somente se todos os casos se comportarem como em um login seguro."""
import importlib
import sys

modulo = importlib.import_module(sys.argv[1] if len(sys.argv) > 1 else "app")
CASOS = [
    ("credencial correta", "ana", "senha-de-laboratorio", "ana"),
    ("senha errada", "ana", "errada", None),
    ("comentario SQL no usuario", "ana' --", "qualquer", None),
    ("condicao sempre verdadeira na senha", "ana", "' OR '1'='1", None),
    ("aspas no usuario", "o'connor", "x", None),
]
falhas = 0
for nome, usuario, senha, esperado in CASOS:
    try:
        obtido = modulo.login(modulo.criar_banco(), usuario, senha)
    except Exception as erro:
        obtido = f"ERRO {type(erro).__name__}"
    ok = obtido == esperado
    falhas += not ok
    print(f"{'OK   ' if ok else 'FALHA'} {nome}: esperado={esperado!r} obtido={obtido!r}")
print(f"{modulo.__name__}: {len(CASOS) - falhas}/{len(CASOS)} casos corretos")
sys.exit(1 if falhas else 0)
