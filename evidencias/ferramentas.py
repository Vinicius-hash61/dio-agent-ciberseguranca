"""Mostra quais arquivos o agente leu em uma sessao. Uso: python evidencias/ferramentas.py <saida.uso.json>"""
import json, os, pathlib, sqlite3, sys
sid = json.load(open(sys.argv[1], encoding="utf8"))["session_id"]
db = sqlite3.connect(f"file:{pathlib.Path(os.environ['LOCALAPPDATA']) / 'hermes/profiles/dio/state.db'}?mode=ro", uri=True)
for (chamadas,) in db.execute("SELECT tool_calls FROM messages WHERE session_id=? AND tool_calls IS NOT NULL ORDER BY id", (sid,)):
    for c in json.loads(chamadas):
        print(c["function"]["name"], c["function"]["arguments"])
