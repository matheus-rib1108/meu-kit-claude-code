"""Simula renda fixa no Brasil com IR regressivo. Uso: python simular.py --valor 1000 --mensal 200 --meses 12 --cdi 13.65 --ipca 5.2"""
import argparse


def ir_aliquota(dias):
    if dias <= 180: return 0.225
    if dias <= 360: return 0.20
    if dias <= 720: return 0.175
    return 0.15


def mensal(taxa_ano):
    return (1 + taxa_ano) ** (1 / 12) - 1


def simular(valor, aporte, meses, taxa_ano, isento=False, custodia=0.0, isencao_custodia=0.0):
    """Cada aporte rende e paga IR pelo seu próprio prazo. Retorna (bruto investido, final líquido)."""
    i = mensal(taxa_ano)
    depositos = [(0, valor)] + [(m, aporte) for m in range(1, meses)]
    investido = final = 0.0
    for mes, v in depositos:
        if v <= 0:
            continue
        n = meses - mes
        bruto = v * (1 + i) ** n
        # shortcut: custódia aplicada pro rata sobre o que passa da isenção, aproximação anual simples
        taxa_c = custodia * max(0.0, 1 - isencao_custodia / max(valor + aporte * meses, 1)) * n / 12
        bruto -= bruto * taxa_c
        lucro = bruto - v
        imposto = 0 if isento or lucro <= 0 else lucro * ir_aliquota(n * 30)
        investido += v
        final += bruto - imposto
    return investido, final


def poupanca_ano(selic, tr_mes):
    base = 0.005 if selic > 0.085 else (1 + selic * 0.7) ** (1 / 12) - 1
    return (1 + base + tr_mes) ** 12 - 1


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--valor", type=float, default=0)
    p.add_argument("--mensal", type=float, default=0)
    p.add_argument("--meses", type=int, required=True)
    p.add_argument("--cdi", type=float, required=True, help="% ao ano")
    p.add_argument("--selic", type=float, help="% ao ano (padrão: CDI + 0,10)")
    p.add_argument("--ipca", type=float, default=5.0, help="% em 12 meses")
    p.add_argument("--ipca-real", type=float, default=7.0, help="juro real do Tesouro IPCA+ em %")
    p.add_argument("--pct-cdb", type=float, default=100, help="% do CDI do CDB")
    p.add_argument("--pct-lci", type=float, default=90, help="% do CDI da LCI/LCA")
    p.add_argument("--tr", type=float, default=0.0, help="TR mensal em %")
    a = p.parse_args()
    if a.meses < 1 or a.valor < 0 or a.mensal < 0 or a.valor + a.mensal <= 0:
        p.error("informe meses >= 1 e algum valor positivo")
    cdi = a.cdi / 100
    selic = (a.selic if a.selic is not None else a.cdi + 0.10) / 100
    ipca_nom = (1 + a.ipca / 100) * (1 + a.ipca_real / 100) - 1
    opcoes = [
        ("Tesouro Selic", selic - 0.001, dict(custodia=0.002, isencao_custodia=10000)),
        (f"CDB {a.pct_cdb:g}% CDI", cdi * a.pct_cdb / 100, {}),
        (f"LCI/LCA {a.pct_lci:g}% CDI (isenta)", cdi * a.pct_lci / 100, dict(isento=True)),
        (f"Tesouro IPCA+ {a.ipca_real:g}% (no vencimento)", ipca_nom, dict(custodia=0.002)),
        ("Poupança", poupanca_ano(selic, a.tr / 100), dict(isento=True)),
    ]
    print(f"{'Opção':42} {'Investido':>12} {'Final líquido':>14} {'Lucro':>11}")
    for nome, taxa, kw in opcoes:
        inv, fin = simular(a.valor, a.mensal, a.meses, taxa, **kw)
        print(f"{nome:42} {inv:12,.2f} {fin:14,.2f} {fin - inv:11,.2f}")
    print(f"\nInflação no período (aprox.): {((1 + a.ipca / 100) ** (a.meses / 12) - 1) * 100:.2f}%")


def _autoteste():
    assert ir_aliquota(180) == 0.225 and ir_aliquota(361) == 0.175 and ir_aliquota(721) == 0.15
    inv, fin = simular(1000, 0, 12, 0.12)  # 12% a.a. por 1 ano, IR 20%
    assert inv == 1000 and abs(fin - 1096.0) < 0.01, fin
    _, fin_isento = simular(1000, 0, 12, 0.12, isento=True)
    assert abs(fin_isento - 1120.0) < 0.01
    assert abs(poupanca_ano(0.1375, 0) - (1.005 ** 12 - 1)) < 1e-9


if __name__ == "__main__":
    _autoteste()
    main()
