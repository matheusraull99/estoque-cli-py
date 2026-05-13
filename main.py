from database import connect
from tabulate import tabulate

def listar(conn, cat=None):
    q = "SELECT * FROM produtos" + (f" WHERE categoria='{cat}'" if cat else "") + " ORDER BY nome"
    rows = conn.execute(q).fetchall()
    print(tabulate([dict(r) for r in rows], headers="keys", tablefmt="rounded_outline"))

def adicionar(conn, nome, qty, preco, cat="Geral"):
    try:
        conn.execute("INSERT INTO produtos (nome,quantidade,preco,categoria) VALUES (?,?,?,?)",(nome,qty,preco,cat))
        conn.commit(); print(f"✓ {nome} adicionado")
    except Exception as e: print(f"Erro: {e}")

def movimentar(conn, nome, qty):
    r = conn.execute("SELECT quantidade FROM produtos WHERE nome=?",(nome,)).fetchone()
    if not r: print("Produto não encontrado"); return
    nova = r[0]+qty
    if nova < 0: print("Estoque insuficiente"); return
    conn.execute("UPDATE produtos SET quantidade=? WHERE nome=?",(nova,nome))
    conn.commit(); print(f"✓ {nome}: {r[0]} → {nova}")

def menu():
    conn = connect()
    while True:
        print("\n[1]Listar [2]Adicionar [3]Entrada [4]Saída [5]Sair")
        op = input("> ")
        if op=="1": listar(conn, input("Categoria (Enter=todas): ") or None)
        elif op=="2":
            n=input("Nome: "); q=int(input("Qtd: ")); p=float(input("Preço: ")); c=input("Categoria [Geral]: ") or "Geral"
            adicionar(conn,n,q,p,c)
        elif op=="3":
            n=input("Produto: "); q=int(input("Qtd entrada: ")); movimentar(conn,n,q)
        elif op=="4":
            n=input("Produto: "); q=int(input("Qtd saída: ")); movimentar(conn,n,-q)
        elif op=="5": break
    conn.close()

if __name__ == "__main__":
    menu()
