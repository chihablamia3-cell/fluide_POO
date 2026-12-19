# Calcul d'écoulement en conduite — POO Python

Modélisation orientée objet de l'écoulement d'un fluide dans une conduite
circulaire, dans le cadre du cours **Physique Numérique — POO en Python (L3)**.

## Concepts POO utilisés (Chapitre 1)

- Classes, objets, `__init__`, `self` (section 1.1)
- Attribut de classe `G = 9.81` (section 1.1.4)
- Encapsulation : `@property`, getters/setters, validation (section 1.2)
- Propriétés calculées : `aire`, `vitesse`, `reynolds`, `regime`, `pertes_pa` (section 1.2)
- Méthodes magiques : `__repr__`, `__str__` (section 1.4)

## Fichier

- `ecoulement.py` : classe `Ecoulement` + exemple d'utilisation

## Utilisation

```bash
python ecoulement.py
```

Les paramètres (ρ, μ, D, L, Q) sont définis dans le bloc `if __name__ == "__main__"`.

## Auteur

Elkeurti Mahdi / Chiheb Lamia — USTHB — 2026/2027