# K2-285 · One star, four implied masses

[Español](#español) · [Source paper](https://doi.org/10.1051/0004-6361/201834001) · [Table A.1](https://research.chalmers.se/publication/509604/file/509604_Fulltext.pdf#page=11)

**The orbital periods and semimajor axes in Table A.1 cannot all describe the same host star under the usual Keplerian interpretation.** The b/c irradiation ratio from the tabulated fluxes is 4.65. The periods imply 2.61 for circular orbits, a 43.82% decrease in this ratio.

![Four implied masses compared with 0.830 solar masses](K2-285-EN.png)

## Reproduce the numbers

Download the repository or clone it, then run the following in its root directory. Python 3.9+ with the standard library is sufficient. No network access or credentials are required.

~~~sh
python check.py
~~~

[inputs.csv](inputs.csv) transcribes the four planetary columns of Table A.1 in Pallé et al. (2019), including the unsigned lower and upper offsets for period and semimajor axis. Flux is in units of Earth insolation. The star's reference mass is 0.830 solar masses from [Table 2](https://research.chalmers.se/publication/509604/file/509604_Fulltext.pdf#page=6).

| Planet | Implied mass (solar) | Endpoint range | Axis at 0.830 solar masses (au) | Flux multiplier at fixed luminosity |
|---|---:|---:|---:|---:|
| b | 0.616 | 0.572–0.663 | 0.042169 | 0.819 |
| c | 1.465 | 1.371–1.563 | 0.068184 | 1.460 |
| d | 1.995 | 1.851–2.146 | 0.087943 | 1.794 |
| e | 3.594 | 3.343–3.852 | 0.110681 | 2.657 |

- Neglecting planet masses, the implied mass in solar units is 4π²a³ / (GM_sun P²). Use metres and seconds, 149597870700 m per au, 86400 s per day and nominal GM_sun = 1.3271244 × 10²⁰ m³/s².
- The endpoint check pairs low a with high P and vice versa. These are sensitivity ranges. A joint statistical interval would require more information on uncertainties and correlations.
- Invert the same law at the reference stellar mass to obtain each conditional axis. The flux multiplier is (printed axis / conditional axis)², holding stellar luminosity fixed.
- For a common star and circular orbits, flux varies as 1/a² and a varies as P^(2/3). Hence F_b/F_c = (7.138048 / 3.471745)^(4/3) = 2.614421. Compare with 234.31 / 50.35 = 4.653625. The ratio from the periods is independent of the assumed stellar mass.

To regenerate both plots, install Pillow in a virtual environment and run the following. The reference images use Segoe UI. Pillow's bundled font is the fallback, so typography can vary.

~~~sh
python -m pip install Pillow==12.2.0
python plot.py
~~~

## Interpretation and limits

[Section 7](https://research.chalmers.se/publication/509604/file/509604_Fulltext.pdf#page=9) discusses the irradiation contrast in connection with atmospheric evolution. Planet b still receives more starlight. This calculation alone cannot establish how much gas either planet lost. It cannot identify the cause of the discrepancy, replace a joint fit, or determine whether another planet could survive in the system. The dynamical replication is separate. This repository covers the table arithmetic only. AI tools assisted with analysis and preparation. No priority claim is made. Corrections and alternative interpretations are welcome via Issues.

## Español

Los periodos y semiejes de la tabla A.1 de Pallé y colaboradores (2019) implican cuatro masas incompatibles para la misma estrella. Con órbitas circulares, el cociente de irradiación entre b y c pasa de 4,65 a 2,61. El contraste baja un 43,82 %. El planeta b sigue recibiendo más luz. Queda abierta la cuestión de cómo afectó esa diferencia a la evolución de las atmósferas.

Ejecuta **python check.py** desde la carpeta del repositorio para reproducir los cálculos sin conexión. Las columnas de la tabla anterior muestran la masa implícita, el intervalo al combinar los extremos publicados, el semieje calculado para una masa de 0,830 soles y el factor por el que cambiaría la irradiación manteniendo fija la luminosidad. Los nuevos semiejes son condicionales. Una revisión de los parámetros físicos exige repetir el ajuste. La comprobación de las simulaciones orbitales se realiza por separado.

![Cuatro masas implícitas frente a la masa publicada](K2-285-ES.png)
