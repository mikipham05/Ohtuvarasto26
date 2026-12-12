
from kps_peli import KPSPeli


class KPSPelaajaVsPelaaja(KPSPeli):
    def _toisen_siirto(self):
        return input("Toisen pelaajan siirto: ")
