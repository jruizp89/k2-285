"""Arithmetic check of Pallé et al. (2019), Tables 2 and A.1. Python 3.9+."""
import csv
from math import pi, isclose
from pathlib import Path

GM_SUN = 1.3271244e20  # nominal solar mass parameter, m^3/s^2
AU = 149597870700  # metres
STAR = 0.830  # Table 2, solar masses

with Path(__file__).with_name("inputs.csv").open(encoding="ascii") as f:
    rows = list(csv.DictReader(f))
assert [r["planet"] for r in rows] == list("bcde")
P = [float(r["days"]) for r in rows]
A = [float(r["au"]) for r in rows]
F = [float(r["flux_earth"]) for r in rows]


def mass(a, p):
    return 4 * pi**2 * (AU * a)**3 / (GM_SUN * (p * 86400)**2)


def axis(p):
    return (GM_SUN * STAR * (p * 86400 / (2 * pi))**2)**(1 / 3) / AU


def main():
    print("planet  M_sun    low     high    a_common_AU   flux_factor")
    last = 0
    for r, p, a in zip(rows, P, A):
        lo = mass(a - float(r["au_minus"]), p + float(r["days_plus"]))
        hi = mass(a + float(r["au_plus"]), p - float(r["days_minus"]))
        assert last < lo < mass(a, p) < hi
        last = hi
        assert isclose(mass(axis(p), p), STAR, rel_tol=1e-12)
        print(f"{r['planet']:>3}   {mass(a,p):8.5f} {lo:8.5f} {hi:8.5f}"
              f"    {axis(p):.6f}      {(a/axis(p))**2:.5f}")
    table = F[0] / F[1]
    kepler = (P[1] / P[0])**(4 / 3)
    assert isclose(kepler, (axis(P[1]) / axis(P[0]))**2)
    assert round(table, 2) == 4.65 and round(kepler, 2) == 2.61
    print(f"b/c flux: table {table:.6f}, Kepler {kepler:.6f},"
          f" change {100*(kepler/table-1):.2f}%")


if __name__ == "__main__":
    main()
