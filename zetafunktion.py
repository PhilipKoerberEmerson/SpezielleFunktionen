import matplotlib.pyplot as plt
from matplotlib.colors import hsv_to_rgb
import numpy as np

def gamma_complex(z):
  """Lanczos-Approximation der Gamma-Funktion für komplexe Arrays."""
  g = 7
  p = np.array(
      [
          0.99999999999980993,
          676.5203681218851,
          -1259.1392167224028,
          771.32342877765313,
          -176.61502916214059,
          12.507343278686905,
          -0.13857109526572012,
          9.9843695780195716e-6,
          1.5056327351493116e-7,
      ],
      dtype=np.complex128,
  )

  z = np.asarray(z, dtype=np.complex128)
  mask = z.real < 0.5
  out = np.empty_like(z, dtype=np.complex128)

  if np.any(~mask):
    zm = z[~mask] - 1.0
    x = p[0] + np.zeros_like(zm)
    for i in range(1, g + 2):
      x = x + p[i] / (zm + i)
    t = zm + g + 0.5
    out[~mask] = np.sqrt(2.0 * np.pi) * (t ** (zm + 0.5)) * np.exp(-t) * x

  if np.any(mask):
    zr = z[mask]
    one_minus_z = 1.0 - zr - 1.0
    x = p[0] + np.zeros_like(one_minus_z)
    for i in range(1, g + 2):
      x = x + p[i] / (one_minus_z + i)
    t = one_minus_z + g + 0.5
    g1mz = np.sqrt(2.0 * np.pi) * (t ** (one_minus_z + 0.5)) * np.exp(-t) * x
    out[mask] = np.pi / (np.sin(np.pi * zr) * g1mz)

  return out


def zeta_dirichlet_eta(s, terms=120):
  """Berechnet zeta(s) = eta(s) / (1 - 2^(1-s)) für ein beliebig geformtes Array s."""
  s = np.asarray(s, dtype=np.complex128)
  idx = np.arange(1, terms + 1, dtype=np.float64)
  signs = np.where((idx % 2.0) == 1.0, 1.0, -1.0)
  eta = np.sum(signs * (idx ** (-s[..., None])), axis=-1)
  denom = 1.0 - (2.0 ** (1.0 - s))
  safe_denom = np.where(np.abs(denom) < 1e-12, 1e-12 + 0j, denom)
  return eta / safe_denom


def zeta_complex(s, terms=120):
  """Wertet zeta(s) über die gesamte komplexe Ebene aus."""
  s = np.asarray(s, dtype=np.complex128)
  mask = s.real < 0.5
  out = np.empty_like(s, dtype=np.complex128)

  if np.any(~mask):
    out[~mask] = zeta_dirichlet_eta(s[~mask], terms=terms)

  if np.any(mask):
    sm = s[mask]
    one_minus_s = 1.0 - sm
    z_1ms = zeta_dirichlet_eta(one_minus_s, terms=terms)
    g_1ms = gamma_complex(one_minus_s)
    factor = (
        (2.0**sm) * (np.pi ** (sm - 1.0)) * np.sin(0.5 * np.pi * sm) * g_1ms
    )
    out[mask] = factor * z_1ms

  return out


def domain_coloring_image(Z):
  """Farbton aus Phase (Winkel), Helligkeit aus Betrag + Höhenlinien."""
  hue = (np.angle(Z) + np.pi) / (2.0 * np.pi)
  mag = np.abs(Z)
  base_v = mag / (1.0 + mag)
  rings = 0.86 + 0.14 * np.cos(2.0 * np.pi * np.log2(mag + 1e-9))
  val = np.clip(base_v * rings, 0.0, 1.0)
  sat = np.full_like(hue, 0.88)
  return hsv_to_rgb(np.stack([hue, sat, val], axis=-1))


# Koordinatengitter in der komplexen Ebene
re_min, re_max = -10.0, 4.0
im_min, im_max = -30.0, 30.0
width, height = 300, 300

re = np.linspace(re_min, re_max, width)
im = np.linspace(im_max, im_min, height)
RE, IM = np.meshgrid(re, im)

Z = zeta_complex(RE + 1j * IM, terms=120)
rgb = domain_coloring_image(Z)

fig, ax = plt.subplots(figsize=(7.5, 8.5))
ax.imshow(rgb, extent=[re_min, re_max, im_min, im_max], aspect="auto")

# Kritischer Streifen, kritische Linie & Achsen
ax.axvspan(
    0.0, 1.0, color="white", alpha=0.08, label="Kritischer Streifen (0 < Re < 1)"
)
ax.axvline(
    0.5,
    color="white",
    ls="--",
    lw=1.3,
    alpha=0.9,
    label="Kritische Linie (Re = 1/2)",
)
ax.axhline(0.0, color="white", lw=0.7, alpha=0.4)
ax.axvline(0.0, color="white", lw=0.7, alpha=0.4)

# Polstelle bei s = 1
ax.scatter(
    [1.0],
    [0.0],
    s=80,
    facecolors="none",
    edgecolors="white",
    lw=2.0,
    zorder=5,
    label="Polstelle (s = 1)",
)

# Erste nicht-triviale Nullstellen auf Re(s) = 0.5
zeros_t = [14.134725, 21.022040, 25.010858]
ax.scatter(
    [0.5] * len(zeros_t),
    zeros_t,
    s=45,
    color="yellow",
    edgecolors="black",
    lw=0.8,
    zorder=6,
    label="Nicht-triviale Nullstellen",
)
ax.scatter(
    [0.5] * len(zeros_t),
    [-t for t in zeros_t],
    s=45,
    color="yellow",
    edgecolors="black",
    lw=0.8,
    zorder=6,
)

# Triviale Nullstellen (-2, -4)
ax.scatter(
    [-2.0, -4.0, -6.0, -8.0, -10.0],
    [0.0, 0.0, 0.0, 0.0, 0.0],
    s=35,
    color="cyan",
    edgecolors="black",
    lw=0.8,
    zorder=6,
    label="Triviale Nullstellen (-2, -4, ...)",
)

ax.set_title("Riemannsche Zeta-Funktion ζ(s) – Phasen-Betrags-Färbung", fontsize=13)
ax.set_xlabel("Realteil Re(s)")
ax.set_ylabel("Imaginärteil Im(s)")
ax.legend(loc="upper right", fontsize=8.5, framealpha=0.85)
plt.tight_layout()
plt.show()