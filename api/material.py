ARTEFACTOS_DB = {
    "espada_espiritual": {"origen": "Juego Base", "modificadores": {"C": 2, "F": 3}, "reglas": "Contra No Muertos, inflige heridas críticas automáticas con 11 o 12 natural en el D12."},
    "espada_veloz": {"origen": "Juego Base", "modificadores": {"C": 0, "F": 0}, "reglas": "Otorga 2 ataques completos por fase de combate en lugar de 1."},
    "armadura_de_borin": {"origen": "Juego Base", "modificadores": {"Def_Fija": 5}, "reglas": "Fija la Def base en 5. No aplica ninguna penalización al Movimiento."},
    "hacha_de_orcos": {"origen": "Torre de Kellar", "modificadores": {"C": 1, "F": 2}, "reglas": "Contra Orcos o Goblins, el objetivo reduce su tirada de armadura en -2."},
    "anillo_de_fuego": {"origen": "Torre de Kellar", "modificadores": {}, "reglas": "Una vez por reto, lanza una línea de fuego. Causa un impacto directo de F6 contra la Def de todos en su camino."},
    "vara_de_sabiduria": {"origen": "Retorno Brujo", "modificadores": {}, "reglas": "Aumenta la reserva del Mago en +2 Puntos de Magia máximos por misión."},
    "brazales_sagrados": {"origen": "Horda de Ogros", "modificadores": {"Def": 1}, "reglas": "Permite al Mago o Elfo aumentar su Def. Compatible con túnicas y capas mágicas."},
    "botas_de_velocidad": {"origen": "Elfo / Bárbaro", "modificadores": {"M": 3}, "reglas": "Añade +3 al Movimiento. Permite repetir tiradas fallidas para esquivar trampas de foso."}
}

EQUIPO_DB = {
    "daga": {"tipo": "Arma", "modificadores": {"C": 0, "F": 0}, "reglas": "Puede arrojarse utilizando la habilidad de Disparo (D) base."},
    "espada_corta": {"tipo": "Arma", "modificadores": {"C": 0, "F": 1}, "reglas": "Permite atacar en diagonal."},
    "espada_ancha": {"tipo": "Arma", "modificadores": {"C": 0, "F": 2}, "reglas": "Requiere una mano libre."},
    "espada_de_combate": {"tipo": "Arma", "modificadores": {"C": 1, "F": 2}, "reglas": "Arma equilibrada."},
    "hacha_de_batalla": {"tipo": "Arma", "modificadores": {"C": 1, "F": 3}, "reglas": "Requiere dos manos obligatorias. No permite usar escudo."},
    "arco_corto": {"tipo": "Arma Distancia", "modificadores": {"D": 0, "F": 3}, "reglas": "Alcance ilimitado en línea de visión."},
    "ballesta": {"tipo": "Arma Distancia", "modificadores": {"D": 1, "F": 4}, "reglas": "No se puede mover y disparar en el mismo turno."},
    "escudo": {"tipo": "Armadura", "modificadores": {"Def": 1}, "reglas": "Ocupa una mano libre."},
    "casco": {"tipo": "Armadura", "modificadores": {"Def": 1}, "reglas": "Acumulable con cualquier armadura."},
    "cota_de_malla": {"tipo": "Armadura", "modificadores": {"Def_Fija": 4}, "reglas": "Fija la Def base en 4. Aplica -1 al Movimiento."},
    "armadura_de_placas": {"tipo": "Armadura", "modificadores": {"Def_Fija": 5}, "reglas": "Fija la Def base en 5. Aplica -2 al Movimiento."}
}