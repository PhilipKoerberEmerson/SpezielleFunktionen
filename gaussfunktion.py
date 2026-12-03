import math
import sys

import matplotlib.pyplot as plt


def gauss_dichte(x, mu=0.0, sigma=1.0):
  """Dichtefunktion der Normalverteilung f(x) mit Erwartungswert mu und Standardabweichung sigma."""
  if sigma <= 0:
    raise ValueError("sigma muss größer als 0 sein.")
  z = (x - mu) / sigma
  return math.exp(-0.5 * z * z) / (sigma * math.sqrt(2.0 * math.pi))


def lies_zahl(text, standard):
  eingabe = input(f"{text} [{standard}]: ").strip()
  return float(eingabe) if eingabe else standard


def main(argv):
  try:
    mu = float(argv[1]) if len(argv) > 1 else lies_zahl("Erwartungswert mu", 0.0)
    sigma = float(argv[2]) if len(argv) > 2 else lies_zahl("Standardabweichung sigma", 1.0)
  except ValueError:
    print("Bitte gültige Zahlen für mu und sigma eingeben.")
    return 1
  if sigma <= 0:
    print("sigma muss größer als 0 sein.")
    return 1

  print(f"f(mu) = f({mu:g}) = {gauss_dichte(mu, mu, sigma):.6f}  (Maximum)")
  for k in (1, 2, 3):
    print(f"f(mu +/- {k} sigma) = {gauss_dichte(mu + k * sigma, mu, sigma):.6f}")

  anzahl = 801
  x_min, x_max = mu - 4 * sigma, mu + 4 * sigma
  xs = [x_min + i * (x_max - x_min) / (anzahl - 1) for i in range(anzahl)]
  ys = [gauss_dichte(x, mu, sigma) for x in xs]

  fig, ax = plt.subplots(figsize=(9, 5.5))
  ax.plot(xs, ys, color="tab:blue", lw=2, label=f"f(x), μ = {mu:g}, σ = {sigma:g}")

  for k, alpha, anteil in ((3, 0.10, "99,7 %"), (2, 0.15, "95,4 %"), (1, 0.25, "68,3 %")):
    bereich = [(x, y) for x, y in zip(xs, ys) if abs(x - mu) <= k * sigma]
    ax.fill_between(
        [p[0] for p in bereich],
        [p[1] for p in bereich],
        color="tab:blue",
        alpha=alpha,
        label=f"μ ± {k}σ ({anteil})",
    )

  ax.axvline(mu, color="black", ls="--", lw=1, label="Erwartungswert μ")
  ax.scatter(
      [mu - sigma, mu + sigma],
      [gauss_dichte(mu - sigma, mu, sigma)] * 2,
      color="red",
      zorder=5,
      label="Wendepunkte (μ ± σ)",
  )

  ax.set_title(r"Gaußsche Glockenkurve  $f(x) = \frac{1}{\sigma\sqrt{2\pi}}"
               r"\,e^{-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2}$")
  ax.set_xlabel("x")
  ax.set_ylabel("f(x)")
  ax.set_ylim(bottom=0)
  ax.grid(alpha=0.3)
  ax.legend(fontsize=9)
  plt.tight_layout()
  plt.show()
  return 0


if __name__ == "__main__":
  sys.exit(main(sys.argv))
