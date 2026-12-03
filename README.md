# Gammafunktion
Eulers Gammafunktion und die Fakultaet um deren Zusammenhang besser zu verstehen. Dazu verwendet dieses Python
Programm die Gammafunktion aus `math` und eine Näherung nach der von Leonhard Euler entdeckten Formel für die Gammafunktion mit wählbarer Iterationszahl.

$$ \Gamma(z)=\int_{0}^{\infty} t^{\,z-1} e^{-t}\,dt $$

$$ \Gamma(n)=(n-1)! $$

## Start unter Linux

`runOnLinux.sh` starten und im Menü die Bessel-, Gamma-, Zeta- oder Gaußfunktion auswählen:

```sh
bash runOnLinux.sh
```

Zusätzliche Kommandozeilenparameter werden an das ausgewählte Python-Skript weitergegeben.

# Zetafunktion

`zetafunktion.py` zeigt die Riemannsche Zetafunktion ζ(s) in der komplexen
Ebene (Re(s) von -10 bis 4, Im(s) von -30 bis 30) als Phasen-Betrags-Färbung:
Der Farbton gibt die Phase an, die Helligkeit und Höhenlinien den Betrag.

$$ \zeta(z) = \sum_{n=1}^{\infty} \frac{1}{n^z}, \qquad \text{mit } z \in \mathbb{C},\ \Re(z) > 1 $$

Für Re(s) ≥ 1/2 wird ζ(s) über die Dirichletsche Etafunktion berechnet,
für Re(s) < 1/2 über die Funktionalgleichung. Dabei wird die Gammafunktion
mit der Lanczos-Näherung ausgewertet – hier zeigt sich wieder der Bezug
zur Gammafunktion. Markiert sind der kritische Streifen (0 < Re(s) < 1),
die kritische Linie Re(s) = 1/2, die Polstelle bei s = 1, die trivialen
Nullstellen bei -2, -4, ... sowie die ersten nicht-trivialen Nullstellen.

# Gaußfunktion

`gaussfunktion.py` berechnet und zeichnet die Dichtefunktion der Normalverteilung
(Gaußsche Glockenkurve):

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}} \exp\left(-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2\right)$$

bzw.

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}} \cdot e^{-\frac{(x-\mu)^2}{2\sigma^2}}$$

```sh
python gaussfunktion.py          # fragt nach μ und σ (Standard: 0 und 1)
python gaussfunktion.py 2 0.5    # μ = 2, σ = 0.5
```

Ausgegeben werden f(μ) (das Maximum) sowie f(μ ± σ), f(μ ± 2σ) und f(μ ± 3σ).
Der Graph zeigt die Kurve im Bereich μ ± 4σ, markiert den Erwartungswert,
die Wendepunkte bei μ ± σ und schattiert die Bereiche μ ± 1σ, 2σ, 3σ
(ca. 68,3 %, 95,4 % und 99,7 % der Fläche).

# Besselfunktion

`besselfunktion.py` berechnet die Besselfunktionen erster Art J_n(x)

$$ J_\nu(x) = \sum_{r=0}^{\infty} \frac{(-1)^r} {\Gamma(\nu+r+1)\,r!} \left(\frac{x}{2}\right)^{2r+\nu} $$

 komplett
selbst – ohne `math`, `numpy` oder `scipy` (matplotlib dient nur zum Zeichnen).
Sinus und Kosinus werden über ihre Taylorreihen berechnet, J_n(x) auf zwei Wegen:

- Potenzreihe: J_n(x) = Σ (-1)^k / (k! (n+k)!) · (x/2)^(2k+n)
- Bessels Integral: J_n(x) = (1/π) ∫₀^π cos(nτ - x·sin τ) dτ (Trapezregel)

```sh
python besselfunktion.py 5 0     # J_0(5) mit beiden Verfahren
python besselfunktion.py k 3     # Graph von J_0 bis J_3
```

Fehlen Parameter, fragt das Programm danach. Der Graph zeigt J_0 bis J_n
für 0 ≤ x ≤ 20 als Kurven (Reihe), Kontrollpunkte aus dem Integral und die per
Bisektion gefundenen Nullstellen. Darunter wird veranschaulicht, dass J_n(x)
der Mittelwert des Integranden cos(nτ - x·sin τ) über [0, π] ist.

## Verwendung von gammafunktion.py

Die Fakultät kann mit einer Zahl als Kommandozeilenparameter berechnet werden:

```sh
python gammafunktion.py 5
```

Die Iterationszahl kann als zweiter Parameter angegeben werden:

```sh
python gammafunktion.py 5 50
python gammafunktion.py k 100
```

Fehlt der zweite Parameter, fragt das Programm immer nach der Iterationszahl,
auch beim Aufruf mit `k`. Sie muss eine positive ganze Zahl sein und gilt
für beide selbstgemachten Berechnungen bzw. Kurven.
Die Produktformel verwendet genau die angegebene Anzahl von Faktoren.
Alle vier numerischen Ergebnisse werden mit genau drei Nachkommastellen
ausgegeben. Die Berechnungen selbst behalten ihre volle Genauigkeit.

![Gammafunktion und Fakultätskurve](kurven.jpg)

Ohne Parameter fragt das Programm nach einer Zahl (oder `k`) und anschließend
nach der Iterationszahl:

```sh
python gammafunktion.py
```

Mit dem Parameter `k` werden die Gammafunktion, die selbstgemachte Gammafunktion
und die Fakultätskurve
von -6 bis 6 in einem eigenen Fenster angezeigt.
Die Zeichenfläche startet mit 800 × 800 Pixeln (8 × 8 Zoll bei 100 dpi);
Fensterrahmen, Werkzeugleiste und Bildschirm-Skalierung können die äußere
Fenstergröße beeinflussen.
Der sichtbare y-Bereich ist ebenfalls auf -6 bis 6 begrenzt.
Beide Achsen haben denselben Maßstab; die Koordinatenachsen bei x = 0
und y = 0 sind hervorgehoben.

```sh
python -m pip install -r requirements.txt
python gammafunktion.py k
```

Der Graph zeigt Gamma(x) in Blau und x! = Gamma(x + 1) in Grün.
Die selbstgemachte Euler-Produktnäherung `gammafunktionSelbstGemacht(x)`
wird in Rot angezeigt, die entsprechende Fakultätsnäherung in Oliv.
Die gewählte Iterationszahl steht in der Legende. Mit steigender
Iterationszahl nähern sich die selbstgemachten Werte den Referenzwerten an.
Die Gammafunktion erweitert dabei die Fakultät
auch auf nicht ganzzahlige Werte. An den Polstellen werden die Kurven
unterbrochen: Gamma(x) ist bei 0, -1, -2, ... nicht definiert,
Gamma(x + 1) bei -1, -2, ... . Werte außerhalb des sichtbaren
y-Bereichs werden nicht angezeigt, aber nicht verändert.

Negative nicht ganzzahlige Werte können ebenfalls eingegeben werden;
an den Polstellen ist die Berechnung nicht definiert.
