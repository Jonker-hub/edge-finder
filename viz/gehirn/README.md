# Edge-Finder Gehirn (3D)

Interaktive Seite: Jeder Schritt der Edge-Finder-Schleife leuchtet im 3D-Gehirn dort auf, wo das Gehirn vergleichbare Arbeit macht. Analogie, keine Hirnkarte.

Live: https://claude.ai/artifact/JD2bksmc4d7WNNihWmrMVk
Lokal: `python3 -m http.server` in diesem Ordner, dann `index.html` öffnen.

## Lizenz und Herkunft
- Basis: Brain Project von Itay Inbar, https://github.com/itayinbarr/brainproject (Code Apache-2.0).
- `brain.json`: abgeleitet aus dessen `brain.glb`, Anatomie © Z-Anatomy und BodyParts3D / DBCLS, **CC BY-SA 4.0**. Registrierte Kerne/Bahnen aus CIT168, Najdenovska 2018, Neudorfer 2020, HCP1065 (CC BY / CC BY-SA 4.0).
- Änderungen: Gefäße, Hirnnerven, Hirnhäute entfernt; Draco entpackt; Geometrie vereinfacht (meshoptimizer, ratio 0.15) und quantisiert; aufgeteilt in `brain.json` (Struktur) und `brain-bin.txt` (Geometrie als Base64), weil der Artifact-Host keine .glb ausliefert. three.js r137 (MIT) liegt lokal bei. Das veränderte Modell steht weiter unter CC BY-SA 4.0.
