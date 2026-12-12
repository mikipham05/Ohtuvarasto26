from tekoaly_parannettu import TekoalyParannettu



from kps_peli import KPSPeli
from tekoaly_parannettu import TekoalyParannettu


class KPSParempiTekoaly(KPSPeli):
    def __init__(self):
        self._tekoaly = TekoalyParannettu(10)

    def _toisen_siirto(self):
        return self._tekoaly.anna_siirto()

    def _aseta_siirto(self, siirto):
        self._tekoaly.aseta_siirto(siirto)

    def _tulosta_siirto(self, siirto):
        print(f"Tietokone valitsi: {siirto}")
