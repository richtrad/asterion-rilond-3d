# Rilond • Asterion, 845 k. l.

**[Rilond V • Vývěsní štíty a palác](https://richtrad.github.io/asterion-rilond-3d/vyvesky/)** · [Obrázkový průvodce 39 vývěskami](https://richtrad.github.io/asterion-rilond-3d/vyvesky/Podle-stitu.html) · [Do hospody U Starý škeble](https://richtrad.github.io/asterion-rilond-3d/vyvesky/Rilond.html#m341) · [Podle vývěsních štítů](https://richtrad.github.io/asterion-rilond-3d/vyvesky/#vyvesky) · [Stažení včetně zdrojů](https://github.com/richtrad/asterion-rilond-3d/releases/tag/v5.0-rc.1)

**[Rilond IV • Starý Rilond a západní tržiště](https://richtrad.github.io/asterion-rilond-3d/ctvrti/)** · [Na nádvoří markraběte](https://richtrad.github.io/asterion-rilond-3d/ctvrti/Rilond.html#m280) · [Stažení včetně zdrojů](https://github.com/richtrad/asterion-rilond-3d/releases/tag/v4.0-rc.1)

**[Rilond III • vývojová verze s přístavem a 287 přístupnými domy](https://richtrad.github.io/asterion-rilond-3d/ulice/)** · [Přímo na molo](https://richtrad.github.io/asterion-rilond-3d/ulice/Rilond.html#m264) · [Stažení včetně zdrojů](https://github.com/richtrad/asterion-rilond-3d/releases/tag/v3.0-rc.1)

## Stálá verze II

[Spustit procházku](https://richtrad.github.io/asterion-rilond-3d/Rilond.html) · [Průvodce a ukázky](https://richtrad.github.io/asterion-rilond-3d/) · [Galerie](https://richtrad.github.io/asterion-rilond-3d/Galerie.html) · [Pěší mapa](https://richtrad.github.io/asterion-rilond-3d/Pesi-mapa.html)

![Citadela nad Durenem](docs/Pohledy/Blender/134.jpg)

Výtvarná rekonstrukce města podle popisu a mapové přílohy modulu *Písky proroctví*. Časovým řezem je konec roku 845 k. l. Při rekonstrukci většiny domů, vnitřních uliček, výšek a vybavení jsem vycházel z odhadu. Pro web je orientační plán vygenerovaný přímo z modelu. Procházku doprovází 180 dvojic pohledů a 40 pěších tras.

## Ke stažení

- [Scéna Blender 4.5](https://github.com/richtrad/asterion-rilond-3d/releases/download/v2.0/Rilond-845.blend)
- [Procházka, web, snímky a Blender v jednom archivu](https://github.com/richtrad/asterion-rilond-3d/releases/download/v2.0/Rilond-845.zip)
- [Kontrolní součty](https://github.com/richtrad/asterion-rilond-3d/releases/download/v2.0/SHA256SUMS.txt)

Po rozbalení otevřete **index.html** nebo samostatný **Rilond.html** v desktopovém prohlížeči s WebGL 2. Síť pro pohyb ve městě není potřeba. **WASD** a myš ovládají chůzi, **M** otevře plán s přenosem, **F** přepne nadhled, **T** nabídne trasy. Klávesou **B** u přístaviště mágů přejedete na ostrov. **I** ukáže další ovládání.

## Vlastní sestavení

Použijte samostatnou kopii ve složce model. Skripty přepisují výsledky ve své pracovní složce. V Pythonu 3.11 nainstalujte závislosti a z adresáře model spusťte následující příkazy.

```sh
python -m pip install -r requirements.txt
python sestavit.py
```

Skript sestaví scény, mapu a samostatnou procházku. Vygenerované soubory nepřepíšou připravenou galerii v docs. Pro vytvoření nové .blend scény spusťte ve stejném adresáři Blender 4.5 s následujícími parametry.

```sh
blender -b --factory-startup --python-exit-code 1 -P Zdroj/blender.py
```

Čísla kamer a kódy adres (#m pro místa, #t pro trasy) jsou samostatná řada, odlišná od tištěné legendy. Blender používá metry, kladné Y směřuje k severu. Změny provedené přímo v Blenderu se do webu automaticky nepromítnou.

Scéna vychází z prostředí Asterionu. Tento repozitář neobsahuje tiskové předlohy. [Licence Three.js a OrbitControls](docs/Licence-Three.txt).
