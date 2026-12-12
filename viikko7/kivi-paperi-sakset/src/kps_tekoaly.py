from tuomari import Tuomari
from tekoaly import Tekoaly


from kps_peli import KPSPeli
from tekoaly import Tekoaly


class KPSTekoaly(KPSPeli):
    def __init__(self):
        self._tekoaly = Tekoaly()

    def _toisen_siirto(self):
        return self._tekoaly.anna_siirto()

    def _tulosta_siirto(self, siirto):
        print(f"Tietokone valitsi: {siirto}")
