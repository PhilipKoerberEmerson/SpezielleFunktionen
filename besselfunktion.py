#!/usr/bin/env python3
"""Besselfunktionen erster Art J_n(x) – komplett selbst berechnet.

Es werden keine Mathe-Bibliotheken (math, numpy, scipy) verwendet.
Matplotlib dient nur zum Zeichnen der selbst berechneten Werte.
"""
import argparse

PI = 3.141592653589793
ZWEI_PI = 2 * PI


def kosinusSelbstGemacht(x: float) -> float:
	"""cos(x) über die Taylorreihe 1 - x²/2! + x⁴/4! - ..."""
	# Auf [-π, π] zurückführen, damit die Reihe schnell konvergiert.
	x = x - ZWEI_PI * round(x / ZWEI_PI)
	summe = 0.0
	term = 1.0
	k = 0
	while abs(term) > 1e-17:
		summe += term
		term *= -x * x / ((2 * k + 1) * (2 * k + 2))
		k += 1
	return summe


def sinusSelbstGemacht(x: float) -> float:
	"""sin(x) = cos(x - π/2)."""
	return kosinusSelbstGemacht(x - PI / 2)


def fakultaet(n: int) -> int:
	ergebnis = 1
	for faktor in range(2, n + 1):
		ergebnis *= faktor
	return ergebnis


def besselReihe(n: int, x: float) -> float:
	"""J_n(x) über die Potenzreihe Σ (-1)^k / (k! (n+k)!) · (x/2)^(2k+n)."""
	if n < 0:
		raise ValueError("Die Ordnung n muss eine nicht-negative ganze Zahl sein.")
	halb = x / 2
	term = halb ** n / fakultaet(n)
	summe = 0.0
	k = 0
	# Mindestens bis k > |x| summieren, weil die Terme vorher noch wachsen können.
	while k <= abs(x) + 2 or abs(term) > 1e-17 * max(1.0, abs(summe)):
		summe += term
		term *= -halb * halb / ((k + 1) * (n + k + 1))
		k += 1
	return summe


def besselIntegral(n: int, x: float, schritte: int = 200) -> float:
	"""J_n(x) über Bessels Integral (1/π) ∫₀^π cos(nτ - x·sin τ) dτ (Trapezregel)."""
	if n < 0:
		raise ValueError("Die Ordnung n muss eine nicht-negative ganze Zahl sein.")
	h = PI / schritte
	summe = 0.0
	for i in range(schritte + 1):
		tau = i * h
		wert = kosinusSelbstGemacht(n * tau - x * sinusSelbstGemacht(tau))
		summe += wert / 2 if i in (0, schritte) else wert
	return summe * h / PI


def nullstellen(n: int, x_max: float, schritt: float = 0.05) -> list:
	"""Sucht Nullstellen von J_n in (0, x_max] per Vorzeichenwechsel und Bisektion."""
	gefunden = []
	a = schritt
	fa = besselReihe(n, a)
	while a < x_max:
		b = a + schritt
		fb = besselReihe(n, b)
		if fa * fb < 0:
			links, rechts, flinks = a, b, fa
			for _ in range(60):
				mitte = (links + rechts) / 2
				fmitte = besselReihe(n, mitte)
				if flinks * fmitte <= 0:
					rechts = mitte
				else:
					links, flinks = mitte, fmitte
			gefunden.append((links + rechts) / 2)
		a, fa = b, fb
	return gefunden


def zeichne_besselfunktionen(max_ordnung: int = 3, x_max: float = 20.0) -> None:
	import matplotlib.pyplot as plt

	farben = ["blue", "red", "green", "orange", "purple", "brown", "teal", "magenta"]
	x_werte = [i / 50 for i in range(int(x_max * 50) + 1)]
	x_integral = [i / 2 for i in range(int(x_max * 2) + 1)]

	fig, (ax, ax_tau) = plt.subplots(2, 1, figsize=(9, 9), dpi=100, height_ratios=[2, 1])
	for n in range(max_ordnung + 1):
		farbe = farben[n % len(farben)]
		ax.plot(x_werte, [besselReihe(n, x) for x in x_werte], color=farbe, label=f"J_{n}(x) (Reihe)")
		ax.plot(
			x_integral, [besselIntegral(n, x) for x in x_integral],
			"o", color=farbe, markersize=3, markerfacecolor="none",
		)
		nst = nullstellen(n, x_max)
		ax.plot(nst, [0] * len(nst), "x", color=farbe, markersize=7)

	ax.plot([], [], "ko", markersize=3, markerfacecolor="none", label="Kontrolle: Bessel-Integral")
	ax.plot([], [], "kx", label="Nullstellen (Bisektion)")
	ax.axhline(0, color="black", linewidth=0.8)
	ax.set_xlim(0, x_max)
	ax.set_xlabel("x")
	ax.set_ylabel("J_n(x)")
	ax.set_title("Besselfunktionen erster Art – selbst berechnet")
	ax.grid(True)
	ax.legend(fontsize=8)

	# Veranschaulichung des Integrals: J_n(x) ist der Mittelwert dieses Integranden über [0, π].
	n_bsp, x_bsp = 0, 5.0
	tau_werte = [i * PI / 400 for i in range(401)]
	integrand = [kosinusSelbstGemacht(n_bsp * t - x_bsp * sinusSelbstGemacht(t)) for t in tau_werte]
	mittelwert = besselIntegral(n_bsp, x_bsp)
	ax_tau.plot(tau_werte, integrand, color="blue", label=f"cos({n_bsp}τ - {x_bsp:g}·sin τ)")
	ax_tau.fill_between(tau_werte, integrand, color="blue", alpha=0.2)
	ax_tau.axhline(mittelwert, color="red", linestyle="--", label=f"Mittelwert = J_{n_bsp}({x_bsp:g}) ≈ {mittelwert:.4f}")
	ax_tau.axhline(0, color="black", linewidth=0.8)
	ax_tau.set_xlim(0, PI)
	ax_tau.set_xlabel("τ")
	ax_tau.set_title("Bessels Integral: J_n(x) = (1/π) ∫₀^π cos(nτ - x·sin τ) dτ")
	ax_tau.grid(True)
	ax_tau.legend(fontsize=8)

	fig.tight_layout()
	plt.show()


def main() -> None:
	parser = argparse.ArgumentParser(
		description="Berechnet die Besselfunktion J_n(x) oder zeichnet mit 'k' die Kurven."
	)
	parser.add_argument("x", nargs="?", help="Stelle x, an der J_n(x) berechnet wird, oder 'k' für den Graphen")
	parser.add_argument("n", nargs="?", type=int, help="Ordnung n (nicht-negativ ganzzahlig); beim Graphen die höchste Ordnung")
	args = parser.parse_args()

	try:
		x = args.x
		if x is None:
			x = input("Bitte gib eine Stelle x ein, oder k für den Graphen: ")
		n = args.n
		if n is None:
			n = int(input("Bitte gib die Ordnung n ein: "))
		if n < 0:
			parser.error("Die Ordnung n muss eine nicht-negative ganze Zahl sein.")
		if x == "k":
			zeichne_besselfunktionen(n)
			return
		x = float(x)
		reihe = besselReihe(n, x)
		integral = besselIntegral(n, x)
	except ValueError as error:
		parser.error(str(error))

	print(f"J_{n}({x}) = {reihe:.6f} (Potenzreihe)")
	print(f"J_{n}({x}) = {integral:.6f} (Bessel-Integral, Trapezregel)")


if __name__ == "__main__":
	main()
