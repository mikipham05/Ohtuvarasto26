
from tuomari import Tuomari


class KPSPeli:
    def pelaa(self):
        tuomari = Tuomari()

        ekan_siirto = input("Ensimmäisen pelaajan siirto: ")

        while self._onko_ok_siirto(ekan_siirto):
            tokan_siirto = self._toisen_siirto()

            if not self._onko_ok_siirto(tokan_siirto):
                break

            self._tulosta_siirto(tokan_siirto)

            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)

            ekan_siirto = input("Ensimmäisen pelaajan siirto: ")
            self._aseta_siirto(ekan_siirto)

        print("Kiitos!")
        print(tuomari)

    def _onko_ok_siirto(self, siirto):
        return siirto in ["k", "p", "s"]

    def _toisen_siirto(self):
        raise NotImplementedError

    def _aseta_siirto(self, siirto):
        pass

    def _tulosta_siirto(self, siirto):
        pass
