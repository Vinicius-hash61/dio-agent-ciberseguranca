"""Confere um relatorio da skill sem usar IA: campos do formato, severidade pela matriz e codigos MITRE da tabela.
Uso: python evidencias/verificar_relatorio.py evidencias/09_config_ssh.md [...]
Nao julga se o texto da analise esta correto: isso continua sendo revisao humana."""
import pathlib
import re
import sys
import unicodedata

RAIZ = pathlib.Path(__file__).resolve().parent.parent
CAMPOS = ["Evidência", "Como seria explorada", "MITRE ATT&CK", "Tríade afetada", "Impacto", "Probabilidade", "Severidade", "Correção", "Como validar"]
MATRIZ = {("alta", "baixo"): "media", ("alta", "medio"): "alta", ("alta", "alto"): "critica",
          ("media", "baixo"): "baixa", ("media", "medio"): "media", ("media", "alto"): "alta",
          ("baixa", "baixo"): "baixa", ("baixa", "medio"): "baixa", ("baixa", "alto"): "media"}
TABELA = set(re.findall(r"^\| (T\d{4}(?:\.\d{3})?) \|", (RAIZ / "agent/knowledge/security-basics.md").read_text(encoding="utf8"), re.M))


def simples(texto):
    return unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()


for nome in sys.argv[1:]:
    texto = pathlib.Path(nome).read_text(encoding="utf8").split("## Resposta", 1)[-1]
    blocos = re.split(r"^#+ Achado:", texto, flags=re.M)[1:]
    print(f"== {pathlib.Path(nome).name}: {len(blocos)} achado(s) no formato da skill")
    certas = 0
    for bloco in blocos:
        titulo = bloco.splitlines()[0].strip()
        campo = {c: m.group(1) for c in CAMPOS if (m := re.search(rf"\*\*{re.escape(c)}:\*\*\s*(.*)", bloco))}
        faltam = [c for c in CAMPOS if c not in campo]
        nivel = {c: (simples(campo.get(c, "")).split() or ["?"])[0].strip(".,") for c in ("Impacto", "Probabilidade", "Severidade")}
        esperado = MATRIZ.get((nivel["Probabilidade"], nivel["Impacto"]))
        ambiguo = bool(re.match(r"\S+ (a|ou) (alt|medi|baix)", simples(campo.get("Impacto", ""))))
        if esperado is None or ambiguo:
            situacao = f"nivel fora da escala (impacto='{campo.get('Impacto', '')[:25]}')"
        elif esperado == nivel["Severidade"]:
            situacao, certas = "severidade confere", certas + 1
        else:
            situacao = f"severidade ERRADA: {nivel['Probabilidade']} x {nivel['Impacto']} = {esperado}, relatorio diz {nivel['Severidade']}"
        print(f"- {titulo}: {situacao}")
        if faltam:
            print(f"    campos ausentes: {', '.join(faltam)}")
    citados = sorted(set(re.findall(r"T\d{4}(?:\.\d{3})?", texto)))
    fora = [c for c in citados if c not in TABELA]
    if blocos:
        print(f"severidade correta: {certas}/{len(blocos)}")
    print(f"codigos MITRE citados: {', '.join(citados) or 'nenhum'} | fora da tabela: {', '.join(fora) or 'nenhum'}")
