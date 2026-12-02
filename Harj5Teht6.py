#/usr/bin/python3
# Tehtävä 6 https://tim.jyu.fi/view/kurssit/tie/itka201/2026s/demot/D5#a1k21d4t1b
#
# Valintalajittelu algoritmi
#
# Author afmansne https://github.com/r453
# Lisenssi CC0 (vapaasti käytettävä)

import random
import time

# Globaalit muuttujat
debug = True  # Aseta True, jos haluat debug-tulostuksen

# Muodosta taulukko, jossa on n kpl satunnaisia kokonaislukuja
def muodosta_taulukko():
    n = 20
    return random.sample(range(1, 101), n)

# Haetaan alueen [n, loppu] pienin alkio ja palautetaan sen indeksi
def hae_pienin_alkio(taulukko, n):
    if len(taulukko) == 0:
        raise ValueError("ERROR: Taulukko on tyhjä")

    pienin_indeksi = n

    if debug:
        print(f"[DEBUG] Aloitetaan pienimmän alkion haku taulukon alueelta {n}-{len(taulukko)-1}")

    for i in range(n + 1, len(taulukko)):
        if taulukko[i] < taulukko[pienin_indeksi]:
            pienin_indeksi = i

    if debug:
        print(f"[DEBUG] Pienin alkio '{taulukko[pienin_indeksi]}' on indeksissä {pienin_indeksi}")
    return pienin_indeksi

def valintalajittelu(taulukko):
    if debug:
        print(f"[DEBUG] Aloitetaan valintalajittelu")
    for n in range(len(taulukko) - 1):
        pienin_indeksi = hae_pienin_alkio(taulukko, n)
        if debug:
            print(f"[DEBUG] Vaihdetaan indeksien {n} ja {pienin_indeksi} alkiot keskenään: {taulukko}")   
        taulukko[pienin_indeksi], taulukko[n] = taulukko[n], taulukko[pienin_indeksi]
        if debug:
            time.sleep(1.0)  # Lisätään pieni viive, jotta debug-tulostus on helpompi seurata
    return taulukko

if __name__ == "__main__":
    taulukko = muodosta_taulukko()
    print(f"Luotu taulukko {taulukko}")
    print("Lajiteltu taulukko:", valintalajittelu(taulukko))
    if not debug:
        print("# Aseta debug = True, jos haluat debug-tulostuksen")
