import numpy as np
import matplotlib.pyplot as plt
import astropy.units as u
from astropy.coordinates import SkyCoord
from astropy.wcs import WCS
from astropy.utils.data import conf
from astroquery.skyview import SkyView

conf.remote_timeout = 60

cibles = [
    ("Gamma Cas",   SkyCoord("00h56m42.53s", "+60d43m00.3s", frame="icrs")),
    ("Epsilon Cas", SkyCoord("01h54m23.73s", "+63d40m12.4s", frame="icrs")),
]

print(f"Séparation angulaire : {cibles[0][1].separation(cibles[1][1]).deg:.2f}°")

fig = plt.figure(figsize=(14, 6))

for i, (nom, coord) in enumerate(cibles, start=1):
    hdus = SkyView.get_images(
        position=coord,
        survey=["DSS"],
        width=2*u.deg,
        height=2*u.deg,
        pixels="800"
    )
    hdu = hdus[0][0]
    wcs = WCS(hdu.header)

    # Contraste adapté (mets [10, 99] si tu veux moins de bruit/étoiles très faibles)
    vmin, vmax = np.nanpercentile(hdu.data, [5, 99.5])

    ax = fig.add_subplot(1, 2, i, projection=wcs)
    ax.imshow(hdu.data, origin="lower", cmap="gray_r", vmin=vmin, vmax=vmax)

    # Cercle rouge autour de l'étoile cible
    ax.scatter(
        coord.ra.deg, coord.dec.deg,
        transform=ax.get_transform("icrs"),
        s=300, edgecolor="red", facecolor="none", lw=1.8, label=nom
    )

    ax.grid(color="tab:blue", ls=":", lw=0.8, alpha=0.7)
    ax.set_xlabel("Ascension Droite (J2000)")
    ax.set_ylabel("Déclinaison (J2000)")
    ax.set_title(f"Carte de champ (2° × 2°) - {nom}")
    ax.legend(loc="upper right")

plt.tight_layout()
plt.savefig("cartes_champ_Cas.png", dpi=300, bbox_inches="tight")
plt.show()