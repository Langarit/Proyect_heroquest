ENEMIGOS_DB = {
    # Pielesverdes
    "goblin": {"nombre": "Goblin",
               "tipo":"Pielesverdes",
               "M": 8, "C": 3, "D": 3, "Def": 2, "F": 3, "H": 1, "A": 1, "V": 5, "reglas": "Escurridizo: Ignora zonas mortales al huir."},
    "orco": {"nombre": "Orco",
               "tipo":"Pielesverdes","M": 6, "C": 4, "D": 3, "Def": 3, "F": 4, "H": 1, "A": 1, "V": 7, "reglas": "Odio a los Enanos: +1 a Combatir contra ellos."},
    "fimir": {"nombre": "Fimir",
               "tipo":"Pielesverdes","M": 5, "C": 5, "D": 0, "Def": 4, "F": 5, "H": 2, "A": 1, "V": 8, "reglas": "Ataque de cola: Un ataque secundario gratuito con Fuerza 3."},

    # No Muertos
    "esqueleto": {"M": 5, "C": 3, "D": 0, "Def": 2, "F": 3, "H": 1, "A": 1, "V": 0, "reglas": "Mente en blanco. Inmune a psicología. Proyectiles físicos le infligen mitad de daño."},
    "zombi": {"M": 4, "C": 2, "D": 0, "Def": 1, "F": 4, "H": 1, "A": 1, "V": 0, "reglas": "Putrefacto: Siempre ataca en último lugar de la iniciativa. Inmune a psicología."},
    "momia": {"M": 3, "C": 5, "D": 0, "Def": 4, "F": 5, "H": 3, "A": 1, "V": 0, "reglas": "Causa Miedo. Sus heridas pudren la carne: impiden curación natural durante la misión."},

    # El Caos / Terror
    "guerrero_del_caos": {"M": 4, "C": 6, "D": 0, "Def": 6, "F": 4, "H": 2, "A": 2, "V": 9, "reglas": "Armadura Pesada: Ignora penalizaciones de movimiento por terreno difícil."},
    "gargola": {"M": 6, "C": 6, "D": 0, "Def": 5, "F": 6, "H": 4, "A": 3, "V": 10, "reglas": "Causa Terror. Vuelo: Puede mover a través de otras miniaturas sin bloquearse."},

    # Expansiones (Ogros y Elfos)
    "ogro_guerrero": {"M": 4, "C": 5, "D": 0, "Def": 5, "F": 6, "H": 5, "A": 2, "V": 8, "reglas": "Aplastamiento: Si saca un 12 natural en el D12 al impactar, causa herida crítica automática."},
    "lobo_del_caos": {"M": 9, "C": 4, "D": 0, "Def": 2, "F": 4, "H": 1, "A": 2, "V": 6, "reglas": "Carga: +1 a Fuerza si mueve 4 o más casillas antes de atacar."}
}
