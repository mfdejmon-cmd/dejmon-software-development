# Instalace a odinstalace

Dejmon Dock 1.0.0

## Požadavky

- Linux, architektura amd64.
- Grafická relace X11.
- Kompatibilní systémové knihovny.
- Správce balíčků APT.

Ověřený systém: Zorin OS 18.2.

Typ grafické relace lze ověřit příkazem:

```bash
echo "$XDG_SESSION_TYPE"
```

## Instalace

V adresáři se staženým balíčkem spusťte:

```bash
sudo apt install ./dejmon-dock_1.0.0_amd64.deb
```

APT zajistí dostupné požadované závislosti.

## Spuštění

Z nabídky aplikací vyberte Dejmon Dock.

Alternativně:

```bash
dejmon-dock
```

## Aktualizace stejné verze

Nejprve ukončete běžící lištu.

```bash
sudo apt install --reinstall ./dejmon-dock_1.0.0_amd64.deb
```

## Odinstalace

Nejprve ukončete lištu.

```bash
sudo apt remove dejmon-dock
```

Případnou systémovou konfiguraci balíčku lze odstranit příkazem:

```bash
sudo apt purge dejmon-dock
```

Uživatelská nastavení nejsou těmito příkazy automaticky odstraněna.

## Umístění souborů

- Aplikace: /opt/dejmon-dock
- Spouštěcí příkaz: /usr/bin/dejmon-dock
- Nastavení: ~/.config/plank
- Skupiny a vlastní spouštěče: ~/.config/dejmon-dock
- Automatické spouštění: ~/.config/autostart/dejmon-dock.desktop

Nastavení je rovněž ukládáno prostřednictvím GSettings/dconf.

Dejmon Dock sdílí některé interní identifikátory a konfiguraci
s Plankem. Nedoporučuje se jejich současné používání.

## Ověřené testy

24. 12. 2026, Dell G15-5530, Zorin OS 18.2:

- Instalace balíčku.
- Spuštění aplikace.
- Automatické spuštění po restartu.
- Odinstalace.
- Restart po odinstalaci bez viditelné chyby.
- Opětovná instalace se zachováním nastavení.

Instalace na systému bez předchozí konfigurace zatím nebyla ověřena.
