#!/usr/bin/env python3
"""
autenticar.py — gera o refresh token de um cliente.

    python3 autenticar.py <slug> [--email cliente@gmail.com]

Copie este arquivo para gbp-auth/<slug>/ ou rode de qualquer lugar passando o slug.
Abre o navegador; o Daniel faz o login com o Gmail que gerencia a ficha.

Sempre usa o OAuth client 41vlcbi2, que e o que esta no GBP_CLIENT_ID do GitHub.
Token emitido por outro client da unauthorized_client na hora de postar.
"""
import argparse, glob, json, os, pickle, sys

CLIENT_ID_CORRETO = "997590535932-41vlcbi2qq45hhfqh6mprktmlhicl2as.apps.googleusercontent.com"
SCOPES = ["https://www.googleapis.com/auth/business.manage"]
AUTH_DIR = os.path.expanduser("~/Documents/AXEL identidade visual/JSON API GMB/gbp-auth")


def achar_client_secret(pasta_cliente):
    """Procura o client_secret do client correto: na pasta do cliente, depois em qualquer outra."""
    candidatos = (glob.glob(os.path.join(pasta_cliente, "client_secret_*.json"))
                  + glob.glob(os.path.join(AUTH_DIR, "*", "client_secret_*.json")))
    for p in candidatos:
        try:
            d = json.load(open(p))
            k = list(d)[0]
            if d[k]["client_id"] == CLIENT_ID_CORRETO:
                return p
        except Exception:
            continue
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--email", default=None, help="Gmail que gerencia a ficha")
    a = ap.parse_args()

    pasta = os.path.join(AUTH_DIR, a.slug)
    os.makedirs(pasta, exist_ok=True)

    cred = achar_client_secret(pasta)
    if not cred:
        print(f"ERRO: nao achei client_secret do client {CLIENT_ID_CORRETO[:30]}...")
        print(f"      Procurei em {pasta} e em {AUTH_DIR}/*/")
        print("      Baixe do Console (projeto 997590535932) ou copie de outro cliente.")
        sys.exit(1)

    # confirma em voz alta qual client vai ser usado — este e o erro que mais custou tempo
    d = json.load(open(cred)); k = list(d)[0]
    print("=" * 60)
    print(f"CLIENTE : {a.slug}")
    print(f"LOGIN   : {a.email or '<o Gmail que gerencia a ficha deste cliente>'}")
    print(f"CLIENT  : {d[k]['client_id'][:40]}...  (OK, e o correto)")
    print(f"ARQUIVO : {cred}")
    print("=" * 60)
    print("Na tela do Google:")
    print("  1. Se abrir outra conta -> 'Usar outra conta'")
    print("  2. 'O Google nao verificou este app' -> Avancado -> Acessar (nao seguro)")
    print("  3. Aceitar a permissao do Business Profile")
    print()

    from google_auth_oauthlib.flow import InstalledAppFlow
    creds = InstalledAppFlow.from_client_secrets_file(cred, SCOPES).run_local_server(port=0)

    destino = os.path.join(pasta, "token.json")
    with open(destino, "wb") as f:
        pickle.dump(creds, f)

    print()
    print(f"token salvo: {destino}")
    print()
    print("Agora grave o secret no GitHub (sufixo em MAIUSCULO, sem hifen):")
    sufixo = a.slug.split("-")[0].upper()
    print(f'  gh secret set GBP_REFRESH_TOKEN_{sufixo} \\')
    print(f'    --repo axelseo/axel-gbp-media --body "{creds.refresh_token}"')
    print()
    print("E confirme quais lojas o token enxerga:")
    print(f"  python3 listar_contas.py {a.slug}")


if __name__ == "__main__":
    main()
