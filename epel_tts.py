# Dictionnaires contenant les correspondances entre les lettres
# et la façon de les épeler.
# https://patorjk.com/software/taag


r"""
  ______                         _
 |  ____|                       (_)
 | |__ _ __ __ _ _ __   ___ __ _ _ ___
 |  __| '__/ _` | '_ \ / __/ _` | / __|
 | |  | | | (_| | | | | (_| (_| | \__ \
 |_|  |_|  \__,_|_| |_|\___\__,_|_|___/
                        )_)
"""

epel_tts_fr = {
    # ==================================================================
    # 1. LETTRES ACCENTUÉES
    # ==================================================================
    "\u00c9": "e majuscule accent aigu",          # [É]
    "\u00e0": "a accent grave",                   # [à]
    "\u00c0": "a majuscule accent grave",         # [À]
    "\u00e8": "e accent grave",                   # [è]
    "\u00E9": "e accent aigü",                    # [é]
    "\u00c8": "e majuscule accent grave",         # [È]
    "\u00f9": "u accent grave",                   # [ù]
    "\u00d9": "u majuscule accent grave",         # [Ù]
    "\u00e2": "a accent circonflexe",             # [â]
    "\u00c2": "a majuscule accent circonflexe",   # [Â]
    "\u00ea": "e accent circonflexe",             # [ê]
    "\u00ca": "e majuscule accent circonflexe",   # [Ê]
    "\u00ee": "i accent circonflexe",             # [î]
    "\u00ce": "i majuscule accent circonflexe",   # [Î]
    "\u00f4": "o accent circonflexe",             # [ô]
    "\u00d4": "o majuscule accent circonflexe",   # [Ô]
    "\u00fb": "u accent circonflexe",             # [û]
    "\u00db": "u majuscule accent circonflexe",   # [Û]
    "\u00eb": "e tréma",                          # [ë]
    "\u00cb": "e majuscule tréma",                # [Ë]
    "\u00ef": "i tréma",                          # [ï]
    "\u00cf": "i majuscule tréma",                # [Ï]
    "\u00fc": "u tréma",                          # [ü]
    "\u00dc": "u majuscule tréma",                # [Ü]
    "\u00ff": "i grec tréma",                     # [ÿ]
    "\u0178": "i grec majuscule tréma",           # [Ÿ]
    "\u00e7": "c cédille",                        # [ç]
    "\u00c7": "c cédille majuscule",              # [Ç]

    # ==================================================================
    # 2. LIGATURES ET LETTRES PARTICULIÈRES
    # ==================================================================
    "\u00e6": "e dans le a",                      # [æ]
    "\u00c6": "e dans le a majuscule",            # [Æ]
    "\u0153": "e dans le o",                      # [œ]
    "\u0152": "e dans le o majuscule",            # [Œ]
    "\u0079": "i grec",                           # [y]
    "\u0077": "double v",                         # [w]


    # ==================================================================
    # 3. LETTRES MAJUSCULES
    # ==================================================================
    "\u0041": "a majuscule",                      # [A]
    "\u0042": "b majuscule",                      # [B]
    "\u0043": "c majuscule",                     # [C]
    "\u0044": "d majuscule",                      # [D]
    "\u0045": "e majuscule",                      # [E]
    "\u0046": "f majuscule",                     # [F]
    "\u0047": "g majuscule",                      # [G]
    "\u0048": "h majuscule",                     # [H]
    "\u0049": "i majuscule",                     # [I]
    "\u004a": "j majuscule",                     # [J]
    "\u004b": "k majuscule",                     # [K]
    "\u004c": "l majuscule",                     # [L]
    "\u004d": "m majuscule",                     # [M]
    "\u004e": "n majuscule",                     # [N]
    "\u004f": "o majuscule",                     # [O]
    "\u0050": "p majuscule",                     # [P]
    "\u0051": "q majuscule",                     # [Q]
    "\u0052": "r majuscule",                     # [R]
    "\u0053": "s majuscule",                     # [S]
    "\u0054": "t majuscule",                     # [T]
    "\u0055": "u majuscule",                     # [U]
    "\u0056": "v majuscule",                     # [V]
    "\u0057": "double v majuscule",              # [W]
    "\u0058": "x majuscule",                     # [X]
    "\u0059": "i grec majuscule",                # [Y]
    "\u005a": "z majuscule",                     # [Z]

    # ==================================================================
    # 4. LETTRES MINUSCULES
    # ==================================================================
    "\u0061": "a",                               # [a]
    "\u0062": "b",                               # [b]
    "\u0063": "c",                               # [c]
    "\u0064": "d",                               # [d]
    "\u0065": "e",                               # [e]
    "\u0066": "f",                               # [f]
    "\u0067": "g",                               # [g]
    "\u0068": "h",                               # [h]
    "\u0069": "i",                               # [i]
    "\u006a": "j",                               # [j]
    "\u006b": "k",                               # [k]
    "\u006c": "l",                               # [l]
    "\u006d": "m",                               # [m]
    "\u006e": "n",                               # [n]
    "\u006f": "o",                               # [o]
    "\u0070": "p",                               # [p]
    "\u0071": "q",                               # [q]
    "\u0072": "r",                               # [r]
    "\u0073": "s",                               # [s]
    "\u0074": "t",                               # [t]
    "\u0075": "u",                               # [u]
    "\u0076": "v",                               # [v]
    # "\u0077": "double v",                        # [w]
    "\u0078": "x",                               # [x]
    # "\u0079": "i grec",                          # [y]
    "\u007a": "z",                               # [z]

    # ==================================================================
    # 5. PONCTUATION
    # ==================================================================
    "\u002c": "virgule",                         # [,]
    "\u002e": "point",                           # [.]
    "\u003b": "point-virgule",                   # [;]
    "\u003a": "deux points",                     # [:]
    "\u003f": "point d'interrogation",           # [?]
    "\u0021": "point d'exclamation",             # [!]
    "\u2026": "points de suspension",            # […]
    "\u0028": "parenthèse ouverte",              # [(]
    "\u0029": "parenthèse fermée",               # [)]
    "\u005b": "crochet ouvert",                  # [[]
    "\u005d": "crochet fermé",                   # []]
    "\u007b": "accolade ouverte",                # [{]
    "\u007d": "accolade fermée",                 # [}]
    "\u00b7": "point médian",                    # [·]
    "\u2030": "pour mille",                      # [‰]
    "\u00a4": "symbole monétaire",               # [¤]

    # ==================================================================
    # 6. APOSTROPHES
    # Les trois formes partagent la valeur "apostrophe" (même prononciation).
    # ==================================================================
    "\u0027": "apostrophe",                      # ['] apostrophe droite (touche 4)
    "\u2019": "apostrophe",                      # [’] typographique — commentaire : même valeur
    "\u02bc": "apostrophe",                      # [ʼ] apostrophe lettre — commentaire : même valeur
    "\u0060": "apostrophe",                      # [`] accent grave détourné — commentaire : même valeur

    # ==================================================================
    # 7. GUILLEMETS (distinction ouvrant / fermant)
    # Chaque paire typographique partage sa valeur.
    # ==================================================================
    "\u00ab": "ouvrez les guillemets",               # [«] chevron
    "\u00bb": "fermez les guillemets",               # [»] chevron
    "\u201c": "ouvrez les guillemets",               # [“] double virgule haute
    "\u201d": "fermez les guillemets",               # [”] double virgule haute
    "\u201e": "ouvrez les guillemets",               # [„] double virgule basse
    "\u201f": "ouvrez les guillemets",               # [‟] double virgule haute renversée (rare)
    "\u0022": "guillemets",                          # ["] droit — commentaire : ouvrant/fermant selon contexte
    "\u2018": "ouvrez les guillemets",               # [‘] simple virgule haute
    "\u201b": "ouvrez les guillemets",               # [‛] simple virgule haute renversée (rare)
    "\u201a": "virgule",                             # [‚] simple virgule basse
    "\u2039": "ouvrez les guillemets",               # [‹] chevron simple
    "\u203a": "fermez les guillemets",               # [›] chevron simple

    # ==================================================================
    # 8. TIRETS ET BARRES
    # Hyphen-minus est polyvalent : valeur "trait d'union" (usage dominant).
    # Demi-cadratin, cadratin et puces partagent la valeur "tiret".
    # ==================================================================
    "\u002d": "trait d'union",                   # [-] hyphen-minus (touche 6) — commentaire : usage dominant
    "\u2010": "trait d'union",                   # [‐] — commentaire : même valeur que la touche 6
    "\u2011": "trait d'union",                   # [‑] insécable — commentaire : même valeur
    "\ufe63": "trait d'union",                   # [﹣] petite variante — commentaire : même valeur
    "\uff0d": "trait d'union",                   # [－] pleine chasse — commentaire : même valeur
    "\u2012": "tiret",                           # [‒] tiret chiffres
    "\u2013": "tiret",                           # [–] demi-cadratin
    "\u2014": "tiret",                           # [—] cadratin
    "\u2015": "tiret",                           # [―] barre horizontale
    "\u2212": "moins",                           # [−] signe moins mathématique
    "\u2022": "tiret",                           # [•] puce — commentaire : lu comme un tiret de liste
    "\u2023": "tiret",                           # [‣] puce triangulaire — commentaire : idem
    "\u002f": "barre oblique",                   # [/]
    "\u005c": "barre oblique inversée",          # [\]
    "\u007c": "barre verticale",                 # [|]
    "\u005f": "tiret bas",                       # [_]

    # ==================================================================
    # 9. SYMBOLES ET SIGNES
    # ==================================================================
    "\u20ac": "euro",                            # [€]
    "\u0024": "dollar",                          # [$]
    "\u00a3": "livre",                           # [£]
    "\u00a2": "cent",                            # [¢]
    "\u0023": "dièse",                          # [#]
    "\u002a": "astérisque",                      # [*]
    "\u0040": "arobase",                         # [@]
    "\u0026": "et commercial",                  # [&]
    "\u0025": "pour cent",                      # [%]
    "\u002b": "plus",                            # [+]
    "\u003d": "égal",                            # [=]
    "\u003c": "inférieur",                       # [<]
    "\u003e": "supérieur",                       # [>]
    "\u005e": "accent circonflexe",              # [^]
    "\u007e": "tilde",                           # [~]
    "\u00b0": "degré",                          # [°]
    "\u00a7": "paragraphe",                      # [§]
    "\u00b6": "paragraphe",                      # [¶] pied de mouche — commentaire : même valeur que §
    "\u2020": "obèle",                           # [†]
    "\u2021": "double obèle",                    # [‡]
    "\u00a9": "copyright",                       # [©]
    "\u00ae": "marque déposée",                   # [®]
    "\u2122": "marque déposée",                  # [™] — commentaire : même valeur que ®
    "\u00d7": "multiplié par",                   # [×]
    "\u00f7": "divisé par",                      # [÷]
    "\u2260": "différent de",                    # [≠]
    "\u2264": "inférieur ou égal",               # [≤]
    "\u2265": "supérieur ou égal",               # [≥]

    # ==================================================================
    # 10. ESPACES (catégorie Zs uniquement)
    # Toutes les largeurs partagent la valeur "espace" (même prononciation).
    # ==================================================================
    "\u0020": "espace",                          # [ ] espace ordinaire
    "\u00a0": "espace",                          # [ ] insécable — commentaire : même valeur
    "\u202f": "espace",                          # [ ] fine insécable — commentaire : même valeur
    "\u2009": "espace",                          # [ ] fine — commentaire : même valeur
    "\u2007": "espace",                          # [ ] insécable chiffres — commentaire : même valeur
    "\u2008": "espace",                          # [ ] de ponctuation — commentaire : même valeur
    "\u200a": "espace",                          # [ ] ultrafine — commentaire : même valeur

    # ==================================================================
    # 11. SPÉCIAL : catégories Zp, Zl et C (contrôle et format)
    # --> Pour tests : Incompatibles avec les codes QR
    # Zp : séparateur de paragraphe ; Zl : séparateur de ligne.
    # C : contrôle, format, usage privé ou caractère non attribué.
    # Ces caractères sont invisibles ou structurels : ils sont soit rendus
    # comme un espace/saut, soit ignorés (valeur vide).
    # ==================================================================
    # --- Zp et Zl (séparateurs de zone) ---
    "\u2029": "espace",                          # [ ] séparateur de paragraphe — commentaire : rendu comme un espace
    "\u2028": "espace",                          # [ ] séparateur de ligne — commentaire : rendu comme un espace

    # --- Cc : caractères de contrôle (ponctuels) ---
    "\u0009": "espace",                          # [ ] tabulation horizontale — commentaire : rendu comme un espace
    "\u000a": "espace",                          # [ ] saut de ligne (LF) — commentaire : rendu comme un espace
    "\u000b": "espace",                          # [ ] tabulation verticale — commentaire : idem
    "\u000c": "espace",                          # [ ] saut de page (FF) — commentaire : idem
    "\u000d": "espace",                          # [ ] retour chariot (CR) — commentaire : idem
    "\u0000": "",                                # [ ] NUL — commentaire : ignoré
    "\u0001": "",                                # [ ] SOH — commentaire : ignoré
    "\u0002": "",                                # [ ] STX — commentaire : ignoré
    "\u0003": "",                                # [ ] ETX — commentaire : ignoré
    "\u0004": "",                                # [ ] EOT — commentaire : ignoré
    "\u0005": "",                                # [ ] ENQ — commentaire : ignoré
    "\u0006": "",                                # [ ] ACK — commentaire : ignoré
    "\u0007": "",                                # [ ] BEL — commentaire : ignoré
    "\u0008": "",                                # [ ] retour arrière (BS) — commentaire : ignoré
    "\u000e": "",                                # [ ] Shift In — commentaire : ignoré
    "\u000f": "",                                # [ ] Shift Out — commentaire : ignoré
    "\u0010": "",                                # [ ] Data Link Escape — commentaire : ignoré
    "\u0011": "",                                # [ ] Device Control 1 — commentaire : ignoré
    "\u0012": "",                                # [ ] Device Control 2 — commentaire : ignoré
    "\u0013": "",                                # [ ] Device Control 3 — commentaire : ignoré
    "\u0014": "",                                # [ ] Device Control 4 — commentaire : ignoré
    "\u0015": "",                                # [ ] Negative Ack — commentaire : ignoré
    "\u0016": "",                                # [ ] Synchronous Idle — commentaire : ignoré
    "\u0017": "",                                # [ ] End of Trans. Block — commentaire : ignoré
    "\u0018": "",                                # [ ] Cancel — commentaire : ignoré
    "\u0019": "",                                # [ ] End of Medium — commentaire : ignoré
    "\u001a": "",                                # [ ] Substitute — commentaire : ignoré
    "\u001b": "",                                # [ ] Escape — commentaire : ignoré
    "\u001c": "",                                # [ ] File Separator — commentaire : ignoré
    "\u001d": "",                                # [ ] Group Separator — commentaire : ignoré
    "\u001e": "",                                # [ ] Record Separator — commentaire : ignoré
    "\u001f": "",                                # [ ] Unit Separator — commentaire : ignoré
    "\u007f": "",                                # [ ] DEL — commentaire : ignoré

    # --- Cf : caractères de format (invisibles) ---
    "\u00ad": "",                                # [­] trait d'union conditionnel (SOFT HYPHEN) — commentaire : ignoré (invisible hors césure)
    "\u200b": "",                                # [​] espace zéro largeur — commentaire : ignoré
    "\u200c": "",                                # [‌] anti-liant (ZWNJ) — commentaire : ignoré
    "\u200d": "",                                # [‍] liant (ZWJ) — commentaire : ignoré
    "\u200e": "",                                # [‎] marque gauche-droite (LRM) — commentaire : ignoré
    "\u200f": "",                                # [‏] marque droite-gauche (RLM) — commentaire : ignoré
    "\u202a": "",                                # [‎] début LRE — commentaire : ignoré
    "\u202b": "",                                # [‏] début RLE — commentaire : ignoré
    "\u202c": "",                                # [‬] fin de directionnalité (PDF) — commentaire : ignoré
    "\u202d": "",                                # [‎] début LRO — commentaire : ignoré
    "\u202e": "",                                # [‏] début RLO — commentaire : ignoré
    "\u2060": "",                                # [⁠] liant sans largeur (WJ) — commentaire : ignoré
    "\ufeff": "",                                # [﻿] BOM / espace zéro insécable — commentaire : ignoré

    # --- Co et Cn : usage privé et non assigné ---
    # Les plages Co (U+E000–U+F8FF) et Cn (non assignés) n'ont pas de
    # lecture possible : à traiter par défaut avec la chaîne vide dans
    # le code du TTS (fallback), sans énumération exhaustive ici.
}



# Générés avec Mistral --> à vérifier

r"""
  ______                                   _
 |  ____|                                 | |
 | |__   ___ _ __   __ _  __ _ _ __   ___ | |
 |  __| / __| '_ \ / _` |/ _` | '_ \ / _ \| |
 | |____\__ \ |_) | (_| | (_| | | | | (_) | |
 |______|___/ .__/ \__,_|\__, |_| |_|\___/|_|
            | |           __/ |
            |_|          |___/
"""



epel_tts_es = {
    # ==================================================================
    # 1. LETRAS ACENTUADAS (MAYÚSCULAS)
    # El español usa la tilde aguda en vocales abiertas y cerradas.
    # ==================================================================
    "\u00c1": "a mayúscula con tilde",           # [Á]
    "\u00c9": "e mayúscula con tilde",           # [É]
    "\u00cd": "i mayúscula con tilde",           # [Í]
    "\u00d3": "o mayúscula con tilde",           # [Ó]
    "\u00da": "u mayúscula con tilde",           # [Ú]

    # ==================================================================
    # 2. LETRAS PARTICULARES DEL ESPAÑOL
    # La ñ (eñe) es la letra distintiva del español.
    # La ü solo aparece en las sílabas gue/gui (pingüino).
    # ==================================================================
    "\u00d1": "eñe mayúscula",                   # [Ñ]
    "\u00f1": "eñe",                             # [ñ] única minúscula especial incluida
    "\u00dc": "u mayúscula con diéresis",        # [Ü]
    "\u00fc": "u con diéresis",                  # [ü] única minúscula especial incluida

    # ==================================================================
    # 3. LETRAS MAYÚSCULAS
    # ==================================================================
    "\u0041": "a mayúscula",                     # [A]
    "\u0042": "b mayúscula",                     # [B]
    "\u0043": "c mayúscula",                     # [C]
    "\u0044": "d mayúscula",                     # [D]
    "\u0045": "e mayúscula",                     # [E]
    "\u0046": "f mayúscula",                     # [F]
    "\u0047": "g mayúscula",                     # [G]
    "\u0048": "h mayúscula",                     # [H]
    "\u0049": "i mayúscula",                     # [I]
    "\u004a": "j mayúscula",                     # [J]
    "\u004b": "k mayúscula",                     # [K]
    "\u004c": "l mayúscula",                     # [L]
    "\u004d": "m mayúscula",                     # [M]
    "\u004e": "n mayúscula",                     # [N]
    "\u004f": "o mayúscula",                     # [O]
    "\u0050": "p mayúscula",                     # [P]
    "\u0051": "q mayúscula",                     # [Q]
    "\u0052": "r mayúscula",                     # [R]
    "\u0053": "s mayúscula",                     # [S]
    "\u0054": "t mayúscula",                     # [T]
    "\u0055": "u mayúscula",                     # [U]
    "\u0056": "v mayúscula",                     # [V]
    "\u0057": "uve doble mayúscula",             # [W] — commentaire : "uve doble" o "doble ve" según región
    "\u0058": "x mayúscula",                     # [X]
    "\u0059": "i griega mayúscula",              # [Y]
    "\u005a": "z mayúscula",                     # [Z]

    # ==================================================================
    # 4. LETRAS MINÚSCULAS
    # ==================================================================
    "\u0061": "a",                               # [a]
    "\u0062": "b",                               # [b]
    "\u0063": "c",                               # [c]
    "\u0064": "d",                               # [d]
    "\u0065": "e",                               # [e]
    "\u0066": "f",                               # [f]
    "\u0067": "g",                               # [g]
    "\u0068": "h",                               # [h]
    "\u0069": "i",                               # [i]
    "\u006a": "j",                               # [j]
    "\u006b": "k",                               # [k]
    "\u006c": "l",                               # [l]
    "\u006d": "m",                               # [m]
    "\u006e": "n",                               # [n]
    "\u006f": "o",                               # [o]
    "\u0070": "p",                               # [p]
    "\u0071": "q",                               # [q]
    "\u0072": "r",                               # [r]
    "\u0073": "s",                               # [s]
    "\u0074": "t",                               # [t]
    "\u0075": "u",                               # [u]
    "\u0076": "v",                               # [v]
    "\u0077": "uve doble",                       # [w]
    "\u0078": "x",                               # [x]
    "\u0079": "i griega",                        # [y]
    "\u007a": "z",                               # [z]

    # ==================================================================
    # 5. PUNTUACIÓN
    # Los signos ¿ y ¡ son exclusivos del español (y del gallego).
    # Se abren y se cierran: ¿...? ¡...!
    # ==================================================================
    "\u00bf": "signo de apertura de interrogación",  # [¿]
    "\u00a1": "signo de apertura de exclamación",    # [¡]
    "\u002c": "coma",                            # [,]
    "\u002e": "punto",                           # [.]
    "\u003b": "punto y coma",                    # [;]
    "\u003a": "dos puntos",                      # [:]
    "\u003f": "signo de cierre de interrogación",    # [?] — commentaire : "cierra" la apertura ¿
    "\u0021": "signo de cierre de exclamación",      # [!] — commentaire : "cierra" la apertura ¡
    "\u2026": "puntos suspensivos",              # […]
    "\u0028": "paréntesis de apertura",          # [(]
    "\u0029": "paréntesis de cierre",            # [)]
    "\u005b": "corchete de apertura",            # [[]]
    "\u005d": "corchete de cierre",              # []]
    "\u007b": "llave de apertura",               # [{]
    "\u007d": "llave de cierre",                 # [}]
    "\u00b7": "punto medio",                     # [·]
    "\u2030": "por mil",                         # [‰]
    "\u00a4": "símbolo monetario",                # [¤]

    # ==================================================================
    # 6. APÓSTROFOS Y COMILLAS
    # El español no usa apóstrofo en palabras propias, pero aparece
    # en extranjerismos y textos importados.
    # ==================================================================
    "\u0027": "apóstrofo",                       # ['] recto
    "\u2019": "apóstrofo",                       # [’] tipográfico — commentaire : mismo valor
    "\u02bc": "apóstrofo",                       # [ʼ] apóstrofo letra — commentaire : mismo valor
    "\u0060": "apóstrofo",                       # [`] acento grave — commentaire : mismo valor

    # ==================================================================
    # 7. COMILLAS (distinción apertura / cierre)
    # Las comillas latinas «» (comillas angulares) son las tradicionales
    # del español; las inglesas “” son las más frecuentes hoy.
    # ==================================================================
    "\u00ab": "comillas de apertura",           # [«] comillas angulares
    "\u00bb": "comillas de cierre",              # [»]
    "\u201c": "comillas de apertura",           # [“] comillas inglesas
    "\u201d": "comillas de cierre",             # [”]
    "\u201e": "comillas de apertura",           # [„] comillas alemanas — commentaire : raro en español
    "\u201f": "comillas de apertura",           # [‟] — commentaire : raro
    "\u0022": "comillas de apertura",           # ["] rectas — commentaire : apertura o cierre según contexto
    "\u2018": "comillas de apertura",          # [‘] comillas simples
    "\u201b": "comillas de apertura",           # [‛] — commentaire : raro
    "\u201a": "comillas de apertura",           # [‚]
    "\u2039": "comillas de apertura",           # [‹] comillas angulares simples
    "\u203a": "comillas de cierre",             # [›]

    # ==================================================================
    # 8. GUIONES Y BARRAS
    # Le trait du clavier vaut « trait d’union » (usage dominant).
    # Rayas (—) y viñetas comparten el valor "raya".
    # ==================================================================
    "\u002d": "guion",                          # [-] guion-menos (teclado) — commentaire : uso dominante
    "\u2010": "guion",                          # [‐] — commentaire : mismo valor
    "\u2011": "guion",                          # [‑] guion de no separación — commentaire : mismo valor
    "\ufe63": "guion",                          # [﹣] — commentaire : mismo valor
    "\uff0d": "guion",                          # [－] ancho completo — commentaire : mismo valor
    "\u2012": "raya",                           # [‒] guion de cifras
    "\u2013": "raya",                           # [–] raja o semirraya — commentaire : "raya menor"
    "\u2014": "raya",                            # [—] raya
    "\u2015": "raya",                           # [―] barra horizontal
    "\u2212": "menos",                          # [−] signo menos matemático
    "\u2022": "raya",                           # [•] viñeta — commentaire : leída como viñeta de lista
    "\u2023": "raya",                           # [‣] viñeta triangular — commentaire : ídem
    "\u002f": "barra",                          # [/] barra oblicua
    "\u005c": "barra invertida",                # [\]
    "\u007c": "barra vertical",                 # [|]
    "\u005f": "guion bajo",                     # [_]

    # ==================================================================
    # 9. SÍMBOLOS Y SIGNOS
    # ==================================================================
    "\u20ac": "euro",                           # [€]
    "\u0024": "dólar",                          # [$]
    "\u00a3": "libra",                          # [£]
    "\u00a2": "centavo",                        # [¢]
    "\u0023": "almuadilla",                     # [#] — commentaire : "almuadilla" (RAE) o "numeral"
    "\u002a": "asterisco",                      # [*]
    "\u0040": "arroba",                         # [@]
    "\u0026": "et",                             # [&] — commentaire : "et" o "ampersand"
    "\u0025": "por ciento",                     # [%]
    "\u002b": "más",                            # [+]
    "\u003d": "igual",                          # [=]
    "\u003c": "menor que",                      # [<]
    "\u003e": "mayor que",                      # [>]
    "\u005e": "circunflejo",                    # [^]
    "\u007e": "virgulilla",                     # [~] — commentaire : también "tilde de la ñ" en español
    "\u00b0": "grado",                          # [°]
    "\u00a7": "párrafo",                        # [§]
    "\u00b6": "párrafo",                        # [¶] calderón — commentaire : mismo valor que §
    "\u2020": "obelisco",                       # [†]
    "\u2021": "doble obelisco",                 # [‡]
    "\u00a9": "copyright",                      # [©]
    "\u00ae": "marca registrada",               # [®]
    "\u2122": "marca registrada",               # [™] — commentaire : mismo valor que ®
    "\u00d7": "multiplicado por",               # [×]
    "\u00f7": "dividido por",                   # [÷]
    "\u2260": "distinto de",                    # [≠]
    "\u2264": "menor o igual que",              # [≤]
    "\u2265": "mayor o igual que",              # [≥]

    # ==================================================================
    # 10. ESPACIOS (categoría Zs únicamente)
    # Todas las anchuras comparten el valor "espacio".
    # ==================================================================
    "\u0020": "espacio",                        # [ ] espacio normal
    "\u00a0": "espacio",                        # [ ] de no separación — commentaire : mismo valor
    "\u202f": "espacio",                        # [ ] estrecho de no separación — commentaire : mismo valor
    "\u2009": "espacio",                        # [ ] fino — commentaire : mismo valor
    "\u2007": "espacio",                        # [ ] de no separación de cifras — commentaire : mismo valor
    "\u2008": "espacio",                        # [ ] de puntuación — commentaire : mismo valor
    "\u200a": "espacio",                        # [ ] extrafino — commentaire : mismo valor

    # ==================================================================
    # 11. SPÉCIAL : catégories Zp, Zl et C (contrôle et format)
    # Zp = separador de párrafo, Zl = separador de línea,
    # C : contrôle, format, usage privé ou caractère non attribué.
    # ==================================================================
    # --- Zp y Zl ---
    "\u2029": "espacio",                        # [ ] separador de párrafo — commentaire : leído como espacio
    "\u2028": "espacio",                        # [ ] separador de línea — commentaire : leído como espacio

    # --- Cc : caracteres de control ---
    "\u0009": "espacio",                        # [ ] tabulación — commentaire : leído como espacio
    "\u000a": "espacio",                        # [ ] salto de línea (LF) — commentaire : leído como espacio
    "\u000b": "espacio",                        # [ ] tabulación vertical — commentaire : ídem
    "\u000c": "espacio",                        # [ ] salto de página (FF) — commentaire : ídem
    "\u000d": "espacio",                        # [ ] retorno de carro (CR) — commentaire : ídem
    "\u0000": "",                              # [ ] NUL — commentaire : ignoré
    "\u0001": "",                              # [ ] SOH — commentaire : ignoré
    "\u0002": "",                              # [ ] STX — commentaire : ignoré
    "\u0003": "",                              # [ ] ETX — commentaire : ignoré
    "\u0004": "",                              # [ ] EOT — commentaire : ignoré
    "\u0005": "",                              # [ ] ENQ — commentaire : ignoré
    "\u0006": "",                              # [ ] ACK — commentaire : ignoré
    "\u0007": "",                              # [ ] BEL — commentaire : ignoré
    "\u0008": "",                              # [ ] retroceso (BS) — commentaire : ignoré
    "\u000e": "",                              # [ ] Shift In — commentaire : ignoré
    "\u000f": "",                              # [ ] Shift Out — commentaire : ignoré
    "\u0010": "",                              # [ ] DLE — commentaire : ignoré
    "\u0011": "",                              # [ ] DC1 — commentaire : ignoré
    "\u0012": "",                              # [ ] DC2 — commentaire : ignoré
    "\u0013": "",                              # [ ] DC3 — commentaire : ignoré
    "\u0014": "",                              # [ ] DC4 — commentaire : ignoré
    "\u0015": "",                              # [ ] NAK — commentaire : ignoré
    "\u0016": "",                              # [ ] SYN — commentaire : ignoré
    "\u0017": "",                              # [ ] ETB — commentaire : ignoré
    "\u0018": "",                              # [ ] CAN — commentaire : ignoré
    "\u0019": "",                              # [ ] EM — commentaire : ignoré
    "\u001a": "",                              # [ ] SUB — commentaire : ignoré
    "\u001b": "",                              # [ ] Escape — commentaire : ignoré
    "\u001c": "",                              # [ ] separador de archivo — commentaire : ignoré
    "\u001d": "",                              # [ ] separador de grupo — commentaire : ignoré
    "\u001e": "",                              # [ ] separador de registro — commentaire : ignoré
    "\u001f": "",                              # [ ] separador de unidad — commentaire : ignoré
    "\u007f": "",                              # [ ] DEL — commentaire : ignoré

    # --- Cf : caracteres de formato (invisibles) ---
    "\u00ad": "",                              # [­] guion suave (SOFT HYPHEN) — commentaire : ignoré
    "\u200b": "",                              # [​] espacio de anchura cero — commentaire : ignoré
    "\u200c": "",                              # [‌] ZWNJ — commentaire : ignoré
    "\u200d": "",                              # [‍] ZWJ — commentaire : ignoré
    "\u200e": "",                              # [‎] marca izquierda-derecha (LRM) — commentaire : ignoré
    "\u200f": "",                              # [‏] marca derecha-izquierda (RLM) — commentaire : ignoré
    "\u202a": "",                              # [‎] inicio LRE — commentaire : ignoré
    "\u202b": "",                              # [‏] inicio RLE — commentaire : ignoré
    "\u202c": "",                              # [‬] fin direccional (PDF) — commentaire : ignoré
    "\u202d": "",                              # [‎] inicio LRO — commentaire : ignoré
    "\u202e": "",                              # [‏] inicio RLO — commentaire : ignoré
    "\u2060": "",                              # [⁠] ligadura de anchura cero (WJ) — commentaire : ignoré
    "\ufeff": "",                              # [﻿] BOM — commentaire : ignoré

    # --- Co et Cn : non énumérables, utiliser la valeur de repli
}

r"""
                       _       _
     /\               | |     (_)
    /  \   _ __   __ _| | __ _ _ ___
   / /\ \ | '_ \ / _` | |/ _` | / __|
  / ____ \| | | | (_| | | (_| | \__ \
 /_/    \_\_| |_|\__, |_|\__,_|_|___/
                  __/ |
                 |___/
"""

epel_tts_en = {
    # ==================================================================
    # L’anglais n’utilise pas de lettres accentuées ; section laissée vide.
    # L’anglais n’utilise pas de lettres accentuées ; section laissée vide.
    
    # ==================================================================

    # ==================================================================
    # 2. SPECIAL LETTERS
    # L’anglais courant n’emploie ni ñ ni ligatures ; æ et œ couvrent les emprunts rares.
    # æ et œ couvrent les emprunts rares.
    # ==================================================================
    "\u00e6": "ash",                             # [æ] — ligature, mots étrangers ou anciens
    "\u00c6": "capital ash",                     # [Æ] — même cas
    "\u0153": "ethel",                           # [œ] — mots étrangers
    "\u0152": "capital ethel",                   # [Œ] — même cas

    # ==================================================================
    # 3. CAPITAL LETTERS
    # À l’oral, les majuscules sont précédées de « majuscule ».
    # ==================================================================
    "\u0041": "capital a",                       # [A]
    "\u0042": "capital b",                       # [B]
    "\u0043": "capital c",                       # [C]
    "\u0044": "capital d",                       # [D]
    "\u0045": "capital e",                       # [E]
    "\u0046": "capital f",                       # [F]
    "\u0047": "capital g",                       # [G]
    "\u0048": "capital h",                       # [H]
    "\u0049": "capital i",                       # [I]
    "\u004a": "capital j",                       # [J]
    "\u004b": "capital k",                       # [K]
    "\u004c": "capital l",                       # [L]
    "\u0058": "capital x",                       # [X]
    "\u004d": "capital m",                       # [M]
    "\u004e": "capital n",                       # [N]
    "\u004f": "capital o",                       # [O]
    "\u0050": "capital p",                       # [P]
    "\u0051": "capital q",                       # [Q]
    "\u0052": "capital r",                       # [R]
    "\u0053": "capital s",                       # [S]
    "\u0054": "capital t",                       # [T]
    "\u0055": "capital u",                       # [U]
    "\u0056": "capital v",                       # [V]
    "\u0057": "capital double u",                # [W] — épeler « majuscule double u »
    "\u0059": "capital y",                       # [Y]
    "\u005a": "capital z",                       # [Z] — « zed » (R.-U.) / « zee » (É.-U.)

    # ==================================================================
    # 4. LOWERCASE LETTERS
    # À l’oral, les minuscules sont épelées par leur seul nom.
    # ==================================================================
    "\u0061": "a",                               # [a]
    "\u0062": "b",                               # [b]
    "\u0063": "c",                               # [c]
    "\u0064": "d",                               # [d]
    "\u0065": "e",                               # [e]
    "\u0066": "f",                               # [f]
    "\u0067": "g",                               # [g]
    "\u0068": "h",                               # [h]
    "\u0069": "i",                               # [i]
    "\u006a": "j",                               # [j]
    "\u006b": "k",                               # [k]
    "\u006c": "l",                               # [l]
    "\u006d": "m",                               # [m]
    "\u006e": "n",                               # [n]
    "\u006f": "o",                               # [o]
    "\u0070": "p",                               # [p]
    "\u0071": "q",                               # [q]
    "\u0072": "r",                               # [r]
    "\u0073": "s",                               # [s]
    "\u0074": "t",                               # [t]
    "\u0075": "u",                               # [u]
    "\u0076": "v",                               # [v]
    "\u0077": "double u",                        # [w]
    "\u0078": "x",                               # [x]
    "\u0079": "y",                               # [y]
    "\u007a": "z",                               # [z] — « zed » (R.-U.) / « zee » (É.-U.)

    # ==================================================================
    # 5. PUNCTUATION
    # L’anglais n’utilise pas de ponctuation ouvrante inversée.
    # ==================================================================
    "\u002c": "comma",                            # [,]
    "\u002e": "full stop",                        # [.]
    "\u003b": "semicolon",                        # [;]
    "\u003a": "colon",                            # [:]
    "\u003f": "question mark",                    # [?]
    "\u0021": "exclamation mark",                 # [!]
    "\u2026": "ellipsis",                         # […]
    "\u0028": "open parenthesis",                 # [(]
    "\u0029": "close parenthesis",                # [)]
    "\u005b": "open bracket",                      # [[]]
    "\u005d": "close bracket",                    # []]
    "\u007b": "open brace",                       # [{]
    "\u007d": "close brace",                      # [}]
    "\u00b7": "middle dot",                       # [·]
    "\u2030": "per mille",                        # [‰]
    "\u00a4": "currency sign",                    # [¤]

    # ==================================================================
    # 6. APOSTROPHES
    # L’apostrophe est fréquente en anglais (contractions et possessifs).
    # Ses trois formes partagent la valeur « apostrophe ».
    # ==================================================================
    "\u0027": "apostrophe",                       # ['] droit (clavier)
    "\u2019": "apostrophe",                       # [’] typographique — même valeur
    "\u02bc": "apostrophe",                       # [ʼ] apostrophe lettre — même valeur
    "\u0060": "apostrophe",                       # [`] accent grave détourné — même valeur

    # ==================================================================
    # 7. GUILLEMETS (ouverture et fermeture)
    # “ ” sont courants en anglais ; « » se rencontre aussi au Royaume-Uni.
    # ==================================================================
    "\u201c": "open quotation mark",              # [“] double ouvrant
    "\u201d": "close quotation mark",             # [”] double fermant
    "\u2018": "open quotation mark",              # [‘] simple ouvrant
    # "\u2019": "close quotation mark",             # [’] — même caractère que l’apostrophe ; ferme aussi les guillemets simples
    "\u0022": "open quotation mark",              # ["] droit — ouvrant ou fermant selon le contexte
    "\u00ab": "open quotation mark",              # [«] guillemets — employés dans certaines typographies britanniques ; même valeur
    "\u00bb": "close quotation mark",             # [»] — même valeur
    "\u201e": "open quotation mark",              # [„] — rare ou importé
    "\u201f": "open quotation mark",              # [‟] — rare
    "\u201b": "open quotation mark",              # [‛] — rare
    "\u201a": "open quotation mark",              # [‚] — rare
    "\u2039": "open quotation mark",              # [‹] guillemet simple — rare
    "\u203a": "close quotation mark",             # [›] guillemet simple — même valeur

    # ==================================================================
    # 8. TIRETS ET BARRES
    # Le trait du clavier vaut « trait d’union » (usage dominant).
    # Les tirets et puces partagent la valeur « tiret ».
    # ==================================================================
    "\u002d": "hyphen",                           # [-] trait d’union (clavier) — dominant use
    "\u2010": "hyphen",                          # [‐] véritable trait d’union — même valeur
    "\u2011": "hyphen",                          # [‑] trait d’union insécable — même valeur
    "\ufe63": "hyphen",                          # [﹣] petite variante — même valeur
    "\uff0d": "hyphen",                          # [－] pleine chasse — même valeur
    "\u2012": "dash",                            # [‒] tiret de chiffre
    "\u2013": "dash",                            # [–] demi-cadratin
    "\u2014": "dash",                            # [—] cadratin
    "\u2015": "dash",                            # [―] barre horizontale
    "\u2212": "minus",                           # [−] signe moins mathématique
    "\u2022": "dash",                            # [•] bullet — lu comme un tiret de liste
    "\u2023": "dash",                            # [‣] puce triangulaire — même valeur
    "\u002f": "slash",                           # [/] — "slash" (UK: "oblique", "stroke")
    "\u005c": "backslash",                       # [\]
    "\u007c": "vertical bar",                    # [|] — aussi appelée « pipe »
    "\u005f": "underscore",                      # [_]

    # ==================================================================
    # 9. SYMBOLES ET SIGNES
    # ==================================================================
    "\u0024": "dollar sign",                      # [$]
    "\u00a3": "pound sign",                      # [£]
    "\u20ac": "euro sign",                       # [€]
    "\u00a2": "cent sign",                        # [¢]
    "\u0023": "hash sign",                       # [#] — "hash" (UK) / "pound" / "number sign" (US)
    "\u002a": "asterisk",                         # [*]
    "\u0040": "at sign",                          # [@]
    "\u0026": "ampersand",                       # [&]
    "\u0025": "percent sign",                     # [%]
    "\u002b": "plus sign",                       # [+]
    "\u003d": "equals sign",                      # [=]
    "\u003c": "less-than sign",                  # [<]
    "\u003e": "greater-than sign",               # [>]
    "\u005e": "caret",                            # [^]
    "\u007e": "tilde",                           # [~]
    "\u00b0": "degree sign",                     # [°]
    "\u00a7": "section sign",                    # [§]
    "\u00b6": "pilcrow",                         # [¶] — même fonction que §, nom anglais distinct
    "\u2020": "dagger",                          # [†]
    "\u2021": "double dagger",                   # [‡]
    "\u00a9": "copyright sign",                  # [©]
    "\u00ae": "registered sign",                 # [®]
    "\u2122": "trademark sign",                  # [™] — même fonction que ®
    "\u00d7": "multiplication sign",             # [×]
    "\u00f7": "division sign",                   # [÷]
    "\u2260": "not equal to",                     # [≠]
    "\u2264": "less than or equal to",            # [≤]
    "\u2265": "greater than or equal to",         # [≥]

    # ==================================================================
    # 10. ESPACES (catégorie Zs uniquement)
    # Toutes les largeurs sont lues comme une espace.
    # ==================================================================
    "\u0020": "space",                            # [ ] espace ordinaire
    "\u00a0": "space",                            # [ ] espace insécable — même valeur
    "\u202f": "space",                            # [ ] espace fine insécable — même valeur
    "\u2009": "space",                            # [ ] espace fine — même valeur
    "\u2007": "space",                            # [ ] espace de chiffre — même valeur
    "\u2008": "space",                            # [ ] espace de ponctuation — même valeur
    "\u200a": "space",                            # [ ] espace ultrafine — même valeur

    # ==================================================================
    # 11. SPÉCIAL : catégories Zp, Zl et C (contrôle et format)
    # Zp : séparateur de paragraphe ; Zl : séparateur de ligne.
    # C : contrôle, format, usage privé ou caractère non attribué.
    # ==================================================================
    # --- Zp et Zl ---
    "\u2029": "space",                            # [ ] séparateur de paragraphe — lu comme une espace
    "\u2028": "space",                            # [ ] séparateur de ligne — lu comme une espace

    # --- Cc : caractères de contrôle ---
    "\u0009": "space",                            # [ ] tabulation — lu comme une espace
    "\u000a": "space",                            # [ ] saut de ligne (LF) — lu comme une espace
    "\u000b": "space",                            # [ ] tabulation verticale — même valeur
    "\u000c": "space",                            # [ ] saut de page (FF) — même valeur
    "\u000d": "space",                            # [ ] retour chariot (CR) — même valeur
    "\u0000": "",                                 # [ ] NUL — ignoré
    "\u0001": "",                                 # [ ] SOH — ignoré
    "\u0002": "",                                 # [ ] STX — ignoré
    "\u0003": "",                                 # [ ] ETX — ignoré
    "\u0004": "",                                 # [ ] EOT — ignoré
    "\u0005": "",                                 # [ ] ENQ — ignoré
    "\u0006": "",                                 # [ ] ACK — ignoré
    "\u0007": "",                                 # [ ] BEL — ignoré
    "\u0008": "",                                 # [ ] retour arrière (BS) — ignoré
    "\u000e": "",                                 # [ ] Shift In — ignoré
    "\u000f": "",                                 # [ ] Shift Out — ignoré
    "\u0010": "",                                 # [ ] DLE — ignoré
    "\u0011": "",                                 # [ ] DC1 — ignoré
    "\u0012": "",                                 # [ ] DC2 — ignoré
    "\u0013": "",                                 # [ ] DC3 — ignoré
    "\u0014": "",                                 # [ ] DC4 — ignoré
    "\u0015": "",                                 # [ ] NAK — ignoré
    "\u0016": "",                                 # [ ] SYN — ignoré
    "\u0017": "",                                 # [ ] ETB — ignoré
    "\u0018": "",                                 # [ ] CAN — ignoré
    "\u0019": "",                                 # [ ] EM — ignoré
    "\u001a": "",                                 # [ ] SUB — ignoré
    "\u001b": "",                                 # [ ] Escape — ignoré
    "\u001c": "",                                 # [ ] séparateur de fichier — ignoré
    "\u001d": "",                                 # [ ] séparateur de groupe — ignoré
    "\u001e": "",                                 # [ ] séparateur d’enregistrement — ignoré
    "\u001f": "",                                 # [ ] séparateur d’unité — ignoré
    "\u007f": "",                                 # [ ] DEL — ignoré

    # --- Cf : caractères de format invisibles ---
    "\u00ad": "",                                 # [­] trait d’union conditionnel — ignoré
    "\u200b": "",                                 # [​] espace sans chasse — ignoré
    "\u200c": "",                                 # [‌] ZWNJ — ignoré
    "\u200d": "",                                 # [‍] ZWJ — ignoré
    "\u200e": "",                                 # [‎] LRM — ignoré
    "\u200f": "",                                 # [‏] RLM — ignoré
    "\u202a": "",                                 # [‎] LRE — ignoré
    "\u202b": "",                                 # [‏] RLE — ignoré
    "\u202c": "",                                 # [‬] PDF — ignoré
    "\u202d": "",                                 # [‎] LRO — ignoré
    "\u202e": "",                                 # [‏] RLO — ignoré
    "\u2060": "",                                 # [⁠] liant sans chasse — ignoré
    "\ufeff": "",                                 # [﻿] BOM — ignoré

    # --- Co et Cn : non énumérables, utiliser la valeur de repli ---
}


r"""
  _____           _                     _
 |  __ \         | |                   (_)
 | |__) |__  _ __| |_ _   _  __ _  __ _ _ ___
 |  ___/ _ \| '__| __| | | |/ _` |/ _` | / __|
 | |  | (_) | |  | |_| |_| | (_| | (_| | \__ \
 |_|   \___/|_|   \__|\__,_|\__, |\__,_|_|___/
                             __/ |
                            |___/
"""


epel_tts_pt = {
    # ==================================================================
    # 1. LETRAS ACENTUADAS (minúsculas e maiúsculas)
    # ==================================================================
    "\u00e1": "a minúsculo com acento agudo",          # [á]
    "\u00c1": "a maiúsculo com acento agudo",          # [Á]
    "\u00e0": "a minúsculo com acento grave",          # [à]
    "\u00c0": "a maiúsculo com acento grave",          # [À]
    "\u00e2": "a minúsculo com acento circunflexo",    # [â]
    "\u00c2": "a maiúsculo com acento circunflexo",    # [Â]
    "\u00e3": "a minúsculo com til",                   # [ã]
    "\u00c3": "a maiúsculo com til",                   # [Ã]
    "\u00e9": "e minúsculo com acento agudo",          # [é]
    "\u00c9": "e maiúsculo com acento agudo",          # [É]
    "\u00ea": "e minúsculo com acento circunflexo",    # [ê]
    "\u00ca": "e maiúsculo com acento circunflexo",    # [Ê]
    "\u00ed": "i minúsculo com acento agudo",          # [í]
    "\u00cd": "i maiúsculo com acento agudo",          # [Í]
    "\u00f3": "o minúsculo com acento agudo",          # [ó]
    "\u00d3": "o maiúsculo com acento agudo",          # [Ó]
    "\u00f4": "o minúsculo com acento circunflexo",    # [ô]
    "\u00d4": "o maiúsculo com acento circunflexo",    # [Ô]
    "\u00f5": "o minúsculo com til",                   # [õ]
    "\u00d5": "o maiúsculo com til",                   # [Õ]
    "\u00fa": "u minúsculo com acento agudo",          # [ú]
    "\u00da": "u maiúsculo com acento agudo",          # [Ú]
    "\u00fc": "u minúsculo com trema",                 # [ü]
    "\u00dc": "u maiúsculo com trema",                 # [Ü]
    "\u00e7": "c cedilha minúsculo",                   # [ç]
    "\u00c7": "c cedilha maiúsculo",                   # [Ç]

    # ==================================================================
    # 2. LETRAS MAIÚSCULAS (básicas)
    # ==================================================================
    "\u0041": "a maiúsculo",                           # [A]
    "\u0042": "bê maiúsculo",                          # [B]
    "\u0043": "cê maiúsculo",                          # [C]
    "\u0044": "dê maiúsculo",                          # [D]
    "\u0045": "e maiúsculo",                           # [E]
    "\u0046": "efe maiúsculo",                         # [F]
    "\u0047": "gê maiúsculo",                          # [G]
    "\u0048": "agá maiúsculo",                         # [H]
    "\u0049": "i maiúsculo",                           # [I]
    "\u004a": "jota maiúsculo",                        # [J]
    "\u004b": "cá maiúsculo",                          # [K]
    "\u004c": "ele maiúsculo",                         # [L]
    "\u004d": "eme maiúsculo",                         # [M]
    "\u004e": "ene maiúsculo",                         # [N]
    "\u004f": "o maiúsculo",                           # [O]
    "\u0050": "pê maiúsculo",                          # [P]
    "\u0051": "quê maiúsculo",                         # [Q]
    "\u0052": "erre maiúsculo",                        # [R]
    "\u0053": "esse maiúsculo",                        # [S]
    "\u0054": "tê maiúsculo",                          # [T]
    "\u0055": "u maiúsculo",                           # [U]
    "\u0056": "vê maiúsculo",                          # [V]
    "\u0057": "dáblio maiúsculo",                      # [W]
    "\u0058": "xis maiúsculo",                         # [X]
    "\u0059": "ípsilon maiúsculo",                     # [Y]
    "\u005a": "zê maiúsculo",                          # [Z]

    # ==================================================================
    # 3. LETRAS MINÚSCULAS (básicas)
    # ==================================================================
    "\u0061": "a",                                     # [a]
    "\u0062": "bê",                                    # [b]
    "\u0063": "cê",                                    # [c]
    "\u0064": "dê",                                    # [d]
    "\u0065": "e",                                     # [e]
    "\u0066": "efe",                                   # [f]
    "\u0067": "gê",                                    # [g]
    "\u0068": "agá",                                   # [h]
    "\u0069": "i",                                     # [i]
    "\u006a": "jota",                                  # [j]
    "\u006b": "cá",                                    # [k]
    "\u006c": "ele",                                   # [l]
    "\u006d": "eme",                                   # [m]
    "\u006e": "ene",                                   # [n]
    "\u006f": "o",                                     # [o]
    "\u0070": "pê",                                    # [p]
    "\u0071": "quê",                                   # [q]
    "\u0072": "erre",                                  # [r]
    "\u0073": "esse",                                  # [s]
    "\u0074": "tê",                                    # [t]
    "\u0075": "u",                                     # [u]
    "\u0076": "vê",                                    # [v]
    "\u0077": "dáblio",                                # [w]
    "\u0078": "xis",                                   # [x]
    "\u0079": "ípsilon",                               # [y]
    "\u007a": "zê",                                    # [z]

    # ==================================================================
    # 4. PONTUAÇÃO
    # ==================================================================
    "\u002c": "vírgula",                               # [,]
    "\u002e": "ponto",                                 # [.]
    "\u003b": "ponto e vírgula",                        # [;]
    "\u003a": "dois pontos",                            # [:]
    "\u003f": "ponto de interrogação",                  # [?]
    "\u0021": "ponto de exclamação",                   # [!]
    "\u2026": "reticências",                           # […]  (reticências = points de suspension)
    "\u0028": "abre parênteses",                       # [(]
    "\u0029": "fecha parênteses",                      # [)]
    "\u005b": "abre colchetes",                        # [[]
    "\u005d": "fecha colchetes",                       # []]
    "\u007b": "abre chaves",                           # [{]
    "\u007d": "fecha chaves",                          # [}]
    "\u00b7": "ponto médio",                           # [·]
    "\u2030": "por mil",                               # [‰]
    "\u00a1": "ponto de exclamação invertido",         # [¡]
    "\u00bf": "ponto de interrogação invertido",       # [¿]

    # ==================================================================
    # 5. APÓSTROFOS
    # As quatro formas partilham o valor "apóstrofo" (mesma pronúncia).
    # ==================================================================
    "\u0027": "apóstrofo",                             # ['] apóstrofo reto (tecla)
    "\u2019": "apóstrofo",                             # [’] tipográfico — mesmo valor
    "\u02bc": "apóstrofo",                             # [ʼ] apóstrofo letra — mesmo valor
    "\u0060": "apóstrofo",                             # [`] acento grave desviado — mesmo valor

    # ==================================================================
    # 6. ASPAS / GUILLEMETS (distinção abre / fecha)
    # Cada par tipográfico partilha o seu valor.
    # ==================================================================
    "\u00ab": "abre aspas",                            # [«] chevron — aspas angulares
    "\u00bb": "fecha aspas",                           # [»]
    "\u201c": "abre aspas",                            # [“] vírgula dupla alta
    "\u201d": "fecha aspas",                           # [”]
    "\u201e": "abre aspas",                            # [„] vírgula dupla baixa
    "\u201f": "abre aspas",                            # [‟] vírgula dupla alta invertida (raro)
    "\u0022": "aspas",                                 # ["] reto — abre/fecha conforme contexto
    "\u2018": "abre aspas",                            # [‘] vírgula simples alta
    "\u201b": "abre aspas",                            # [‛] vírgula simples alta invertida (raro)
    "\u201a": "vírgula",                               # [‚] vírgula simples baixa
    "\u2039": "abre aspas",                            # [‹] chevron simples
    "\u203a": "fecha aspas",                           # [›]

    # ==================================================================
    # 7. TRAÇOS E BARRAS
    # Hífen é polivalente: valor "hífen" (uso dominante).
    # Meia-quadratina, quadratina e marcadores partilham o valor "traço".
    # ==================================================================
    "\u002d": "hífen",                                 # [-] hífen (tecla) — uso dominante
    "\u2010": "hífen",                                 # [‐] — mesmo valor
    "\u2011": "hífen",                                 # [‑] hífen não quebrável — mesmo valor
    "\ufe63": "hífen",                                 # [﹣] pequena variante — mesmo valor
    "\uff0d": "hífen",                                 # [－] largura total — mesmo valor
    "\u2012": "traço",                                 # [‒] traço de algarismos
    "\u2013": "traço",                                 # [–] meia-quadratina (travessão curto)
    "\u2014": "traço",                                 # [—] quadratina (travessão longo)
    "\u2015": "traço",                                 # [―] barra horizontal
    "\u2212": "sinal de menos",                        # [−] sinal matemático de menos
    "\u2022": "traço",                                 # [•] marcador — lido como traço de lista
    "\u2023": "traço",                                 # [‣] marcador triangular — idem
    "\u002f": "barra",                                 # [/]
    "\u005c": "barra invertida",                       # [\]
    "\u007c": "barra vertical",                        # [|]
    "\u005f": "traço baixo",                           # [_]  (sublinhado / underscore)

    # ==================================================================
    # 8. SÍMBOLOS E SIGNOS
    # ==================================================================
    "\u20ac": "euro",                                  # [€]
    "\u0024": "dólar",                                 # [$]
    "\u00a3": "libra",                                 # [£]
    "\u00a2": "centavo",                               # [¢]
    "\u0023": "cerquilha",                             # [#]  (tralha / cardinal / cerquilha)
    "\u002a": "asterisco",                             # [*]
    "\u0040": "arroba",                                # [@]
    "\u0026": "e comercial",                           # [&]
    "\u0025": "por cento",                             # [%]
    "\u002b": "mais",                                  # [+]
    "\u003d": "igual",                                 # [=]
    "\u003c": "menor que",                              # [<]
    "\u003e": "maior que",                              # [>]
    "\u005e": "acento circunflexo",                    # [^]
    "\u007e": "til",                                   # [~]
    "\u00b0": "grau",                                  # [°]
    "\u00a7": "parágrafo",                             # [§]
    "\u00b6": "parágrafo",                             # [¶]  (parágrafo / pilcrow — mesmo valor que §)
    "\u2020": "obelisco",                              # [†]  (adaga / obelisco)
    "\u2021": "obelisco duplo",                        # [‡]
    "\u00a9": "direitos de autor",                     # [©]  (copyright)
    "\u00ae": "marca registada",                       # [®]
    "\u2122": "marca registada",                       # [™]  — mesmo valor que ®
    "\u00d7": "vezes",                                 # [×]  (multiplicado por)
    "\u00f7": "dividido por",                          # [÷]
    "\u2260": "diferente de",                          # [≠]
    "\u2264": "menor ou igual",                        # [≤]
    "\u2265": "maior ou igual",                        # [≥]

    # ==================================================================
    # 9. ESPAÇOS (categoria Zs apenas)
    # Todas as larguras partilham o valor "espaço" (mesma pronúncia).
    # ==================================================================
    "\u0020": "espaço",                                # [ ] espaço normal
    "\u00a0": "espaço",                                # [ ] espaço não quebrável — mesmo valor
    "\u202f": "espaço",                                # [ ] espaço fino não quebrável — mesmo valor
    "\u2009": "espaço",                                # [ ] espaço fino — mesmo valor
    "\u2007": "espaço",                                # [ ] espaço não quebrável de algarismos — mesmo valor
    "\u2008": "espaço",                                # [ ] espaço de pontuação — mesmo valor
    "\u200a": "espaço",                                # [ ] espaço ultrafino — mesmo valor

    # ==================================================================
    # 10. ESPECIAL: categorias Zp, Zl e C (controlo e formato)
    # --> Para testes: Incompatíveis com códigos QR
    # Zp : séparateur de paragraphe ; Zl : séparateur de ligne.
    # C : contrôle, format, usage privé ou caractère non attribué.
    # Estes caracteres são invisíveis ou estruturais: ou são
    # renderizados como um espaço/salto, ou ignorés (valor vazio).
    # ==================================================================
    # --- Zp e Zl (separadores de zona) ---
    "\u2029": "espaço",                                # [ ] separador de parágrafo — renderizado como espaço
    "\u2028": "espaço",                                # [ ] separador de linha — renderizado como espaço

    # --- Cc : caracteres de controlo (pontuais) ---
    "\u0009": "espaço",                                # [ ] tabulação horizontal — renderizado como espaço
    "\u000a": "espaço",                                # [ ] mudança de linha (LF) — renderizado como espaço
    "\u000b": "espaço",                                # [ ] tabulação vertical — idem
    "\u000c": "espaço",                                # [ ] mudança de página (FF) — idem
    "\u000d": "espaço",                                # [ ] retorno de carro (CR) — idem
    "\u0000": "",                                      # [ ] NUL — ignoré
    "\u0001": "",                                      # [ ] SOH — ignoré
    "\u0002": "",                                      # [ ] STX — ignoré
    "\u0003": "",                                      # [ ] ETX — ignoré
    "\u0004": "",                                      # [ ] EOT — ignoré
    "\u0005": "",                                      # [ ] ENQ — ignoré
    "\u0006": "",                                      # [ ] ACK — ignoré
    "\u0007": "",                                      # [ ] BEL — ignoré
    "\u0008": "",                                      # [ ] retour arrière (BS) — ignoré
    "\u000e": "",                                      # [ ] Shift In — ignoré
    "\u000f": "",                                      # [ ] Shift Out — ignoré
    "\u0010": "",                                      # [ ] Data Link Escape — ignoré
    "\u0011": "",                                      # [ ] Device Control 1 — ignoré
    "\u0012": "",                                      # [ ] Device Control 2 — ignoré
    "\u0013": "",                                      # [ ] Device Control 3 — ignoré
    "\u0014": "",                                      # [ ] Device Control 4 — ignoré
    "\u0015": "",                                      # [ ] Negative Ack — ignoré
    "\u0016": "",                                      # [ ] Synchronous Idle — ignoré
    "\u0017": "",                                      # [ ] End of Trans. Block — ignoré
    "\u0018": "",                                      # [ ] Cancel — ignoré
    "\u0019": "",                                      # [ ] End of Medium — ignoré
    "\u001a": "",                                      # [ ] Substitute — ignoré
    "\u001b": "",                                      # [ ] Escape — ignoré
    "\u001c": "",                                      # [ ] File Separator — ignoré
    "\u001d": "",                                      # [ ] Group Separator — ignoré
    "\u001e": "",                                      # [ ] Record Separator — ignoré
    "\u001f": "",                                      # [ ] Unit Separator — ignoré
    "\u007f": "",                                      # [ ] DEL — ignoré

    # --- Cf : caracteres de formato (invisíveis) ---
    "\u00ad": "",                                      # [­] hífen condicional (SOFT HYPHEN) — ignoré (invisível fora de corte)
    "\u200b": "",                                      # [​] espaço de largura zero — ignoré
    "\u200c": "",                                      # [‌] não-ligador (ZWNJ) — ignoré
    "\u200d": "",                                      # [‍] ligador (ZWJ) — ignoré
    "\u200e": "",                                      # [‎] marca esquerda-direita (LRM) — ignoré
    "\u200f": "",                                      # [‏] marca direita-esquerda (RLM) — ignoré
    "\u202a": "",                                      # [‎] início LRE — ignoré
    "\u202b": "",                                      # [‏] início RLE — ignoré
    "\u202c": "",                                      # [‬] fim de direccionalidade (PDF) — ignoré
    "\u202d": "",                                      # [‎] início LRO — ignoré
    "\u202e": "",                                      # [‏] início RLO — ignoré
    "\u2060": "",                                      # [⁠] ligador sem largura (WJ) — ignoré
    "\ufeff": "",                                      # [﻿] BOM / espaço não quebrável de largura zero — ignoré

    # --- Co e Cn : uso privado e não atribuído ---
    # As gamas Co (U+E000–U+F8FF) e Cn (não atribuídos) não têm
    # leitura possível: a tratar por defeito com a cadeia vazia no
    # código do TTS (fallback), sem enumeração exaustiva aqui.
}

r"""
           _ _                                _
     /\   | | |                              | |
    /  \  | | | ___ _ __ ___   __ _ _ __   __| |
   / /\ \ | | |/ _ \ '_ ` _ \ / _` | '_ \ / _` |
  / ____ \| | |  __/ | | | | | (_| | | | | (_| |
 /_/    \_\_|_|\___|_| |_| |_|\__,_|_| |_|\__,_|

"""


epel_tts_de = {
    # ==================================================================
    # 1. BUCHSTABEN MIT UMLAUT UND SCHARFEM S
    # Deutsch verwendet ä, ö, ü (Umlaute) und ß (Eszett/scharfes S).
    # ==================================================================
    "\u00c4": "a mit umlaut gross",              # [Ä]
    "\u00e4": "a mit umlaut",                    # [ä]
    "\u00d6": "o mit umlaut gross",              # [Ö]
    "\u00f6": "o mit umlaut",                    # [ö]
    "\u00dc": "u mit umlaut gross",              # [Ü]
    "\u00fc": "u mit umlaut",                    # [ü]
    "\u00df": "eszett",                          # [ß] — commentaire : "scharfes s", keine Grossbuchstabe (bis 2017: ẞ als Ausnahme)

    # ==================================================================
    # 2. BESONDERE BUCHSTABEN UND LIGATUREN
    # Ä, ö, ü sind bereits in Sektion 1. Hier: seltene Zeichen.
    # ==================================================================
    "\u00e6": "ae ligatur",                      # [æ] — commentaire : Fremdwort (z. B. Enzyklopädie alt)
    "\u00c6": "ae ligatur gross",                # [Æ]
    "\u0153": "oe ligatur",                      # [œ] — commentaire : Fremdwort
    "\u0152": "oe ligatur gross",                # [Œ]

    # ==================================================================
    # 3. GROSSBUCHSTABEN
    # Aussprache: "grosses A", "grosses B", usw.
    # ==================================================================
    "\u0041": "grosses a",                       # [A]
    "\u0042": "grosses b",                       # [B]
    "\u0043": "grosses c",                       # [C]
    "\u0044": "grosses d",                       # [D]
    "\u0045": "grosses e",                       # [E]
    "\u0046": "grosses f",                       # [F]
    "\u0047": "grosses g",                       # [G]
    "\u0048": "grosses h",                       # [H]
    "\u0049": "grosses i",                       # [I]
    "\u004a": "grosses j",                       # [J]
    "\u004b": "grosses k",                       # [K]
    "\u004c": "grosses l",                       # [L]
    "\u004d": "grosses m",                       # [M]
    "\u004e": "grosses n",                       # [N]
    "\u004f": "grosses o",                       # [O]
    "\u0050": "grosses p",                       # [P]
    "\u0051": "grosses q",                       # [Q]
    "\u0052": "grosses r",                       # [R]
    "\u0053": "grosses s",                       # [S]
    "\u0054": "grosses t",                       # [T]
    "\u0055": "grosses u",                       # [U]
    "\u0056": "grosses v",                       # [V]
    "\u0057": "grosses w",                       # [W]
    "\u0058": "grosses x",                       # [X]
    "\u0059": "grosses y",                       # [Y]
    "\u005a": "grosses z",                       # [Z]

    # ==================================================================
    # 4. KLEINBUCHSTABEN
    # Aussprache: nur der Buchstabe, ohne "kleines" davor.
    # ==================================================================
    "\u0061": "a",                               # [a]
    "\u0062": "b",                               # [b]
    "\u0063": "c",                               # [c]
    "\u0064": "d",                               # [d]
    "\u0065": "e",                               # [e]
    "\u0066": "f",                               # [f]
    "\u0067": "g",                               # [g]
    "\u0068": "h",                               # [h]
    "\u0069": "i",                               # [i]
    "\u006a": "j",                               # [j]
    "\u006b": "k",                               # [k]
    "\u006c": "l",                               # [l]
    "\u006d": "m",                               # [m]
    "\u006e": "n",                               # [n]
    "\u006f": "o",                               # [o]
    "\u0070": "p",                               # [p]
    "\u0071": "q",                               # [q]
    "\u0072": "r",                               # [r]
    "\u0073": "s",                               # [s]
    "\u0074": "t",                               # [t]
    "\u0075": "u",                               # [u]
    "\u0076": "v",                               # [v]
    "\u0077": "w",                               # [w]
    "\u0078": "x",                               # [x]
    "\u0079": "y",                               # [y]
    "\u007a": "z",                               # [z]

    # ==================================================================
    # 5. SATZZEICHEN
    # Deutsch verwendet keine umgekehrten Satzzeichen am Anfang.
    # ==================================================================
    "\u002c": "komma",                           # [,]
    "\u002e": "punkt",                           # [.]
    "\u003b": "semikolon",                        # [;]
    "\u003a": "doppelpunkt",                      # [:]
    "\u003f": "fragezeichen",                     # [?]
    "\u0021": "ausrufezeichen",                  # [!]
    "\u2026": "auslassungspunkte",                # […] — commentaire : auch "ellipsis" oder "punkte"
    "\u0028": "klammer auf",                     # [(]
    "\u0029": "klammer zu",                      # [)]
    "\u005b": "eckige klammer auf",              # [[]
    "\u005d": "eckige klammer zu",               # []]
    "\u007b": "geschweifte klammer auf",         # [{]
    "\u007d": "geschweifte klammer zu",          # [}]
    "\u00b7": "mittelpunkt",                     # [·]
    "\u2030": "promille",                        # [‰]
    "\u00a4": "währungszeichen",                 # [¤]

    # ==================================================================
    # 6. APOSTROphe UND ANFÜHRUNGSZEICHEN
    # Das Apostroph ist im Deutschen selten (Fremdwörter, Auslassungen).
    # ==================================================================
    "\u0027": "apostroph",                       # ['] — commentaire : auch "auslassungszeichen"
    "\u2019": "apostroph",                       # [’] — commentaire : typografisch, gleicher wert
    "\u02bc": "apostroph",                       # [ʼ] — commentaire : buchstaben-apostroph
    "\u0060": "apostroph",                       # [`] — commentaire : akzentzeichen, gleicher wert

    # ==================================================================
    # 7. ANFÜHRUNGSZEICHEN (unterscheidung auf/zu)
    # Deutsche Anführungszeichen: „…" (unten-oben) oder »…« (innen-außen).
    # Englische "…" werden zunehmend verwendet.
    # ==================================================================
    "\u201e": "anführungszeichen auf",           # [„] — commentaire : deutsches öffnen, unten
    "\u201c": "anführungszeichen zu",           # [“] — commentaire : englisches öffnen, oben
    # "\u201c": "anführungszeichen auf",           # [“] — précision : gleiches zeichen, siehe oben
    "\u201d": "anführungszeichen zu",            # [”] — commentaire : englisches schliessen, oben
    # "\u201e": "anführungszeichen auf",           # [„] — précision : deutsches öffnen
    "\u201f": "anführungszeichen zu",            # [‟] — commentaire : selten
    "\u00bb": "anführungszeichen auf",           # [»] — commentaire : französisches/deutsches innen-öffnen
    "\u00ab": "anführungszeichen zu",            # [«] — commentaire : französisches/deutsches innen-schliessen
    "\u0022": "anführungszeichen",               # ["] — commentaire : gerade, kontextabhängig auf/zu
    "\u2018": "anführungszeichen zu",           # [‘] — commentaire : einfaches öffnen
    # "\u2019": "anführungszeichen zu",            # [’] — précision : einfaches schliessen, gleiches zeichen wie apostroph
    "\u201a": "anführungszeichen auf",           # [‚] — commentaire : einfach, unten
    "\u201b": "anführungszeichen zu",            # [‛] — commentaire : selten
    "\u2039": "anführungszeichen auf",           # [‹] — commentaire : einfach, innen-öffnen
    "\u203a": "anführungszeichen zu",            # [›] — commentaire : einfach, innen-schliessen

    # ==================================================================
    # 8. STRICHE UND LINIEN
    # Der Bindestrich (hyphen-minus) ist vielseitig: wert "bindestrich".
    # Gedankenstrich, Halbgeviertstrich und Aufzählungszeichen: "gedankenstrich".
    # ==================================================================
    "\u002d": "bindestrich",                     # [-] — commentaire : hyphen-minus, hauptverwendung
    "\u2010": "bindestrich",                     # [‐] — commentaire : echter bindestrich
    "\u2011": "bindestrich",                     # [‑] — commentaire : geschützter bindestrich
    "\ufe63": "bindestrich",                     # [﹣] — commentaire : kleine variante
    "\uff0d": "bindestrich",                     # [－] — commentaire : vollbreite
    "\u2012": "gedankenstrich",                  # [‒] — commentaire : zahlenstrich
    "\u2013": "gedankenstrich",                  # [–] — commentaire : halbgeviertstrich (en dash)
    "\u2014": "gedankenstrich",                  # [—] — commentaire : geviertstrich (em dash)
    "\u2015": "gedankenstrich",                  # [―] — commentaire : horizontale linie
    "\u2212": "minuszeichen",                    # [−] — commentaire : mathematisches minus
    "\u2022": "gedankenstrich",                  # [•] — commentaire : aufzählungszeichen, als strich gelesen
    "\u2023": "gedankenstrich",                  # [‣] — commentaire : dreieckiges aufzählungszeichen
    "\u002f": "schrägstrich",                    # [/] — commentaire : "slash"
    "\u005c": "umgekehrter schrägstrich",         # [\] — commentaire : "backslash"
    "\u007c": "senkrechter strich",              # [|] — commentaire : auch "pipe"
    "\u005f": "unterstrich",                     # [_] — commentaire : "underscore"

    # ==================================================================
    # 9. SYMBOLE UND ZEICHEN
    # ==================================================================
    "\u20ac": "eurozeichen",                     # [€]
    "\u0024": "dollarzeichen",                   # [$]
    "\u00a3": "pfundzeichen",                    # [£]
    "\u00a2": "centzeichen",                     # [¢]
    "\u0023": "raute",                           # [#] — commentaire : "raute", "kreuz", "nummernzeichen"
    "\u002a": "sternchen",                       # [*] — commentaire : auch "asterisk"
    "\u0040": "at-zeichen",                      # [@] — commentaire : "klammeraffe", "at"
    "\u0026": "kaufmanns-und",                   # [&] — commentaire : "et", "ampersand", "und-zeichen"
    "\u0025": "prozentzeichen",                  # [%]
    "\u002b": "pluszeichen",                    # [+]
    "\u003d": "gleichheitszeichen",               # [=]
    "\u003c": "kleiner-als",                      # [<]
    "\u003e": "grösser-als",                      # [>]
    "\u005e": "dachzeichen",                     # [^] — commentaire : "zirkumflex", "dach"
    "\u007e": "tilde",                           # [~] — commentaire : "schlange", "wellenlinie"
    "\u00b0": "gradzeichen",                     # [°]
    "\u00a7": "paragraphzeichen",                # [§] — commentaire : "paragraf"
    "\u00b6": "absatzzeichen",                   # [¶] — commentaire : "pilcrow", gleiche funktion wie §
    "\u2020": "kreuz",                           # [†] — commentaire : "dagger", "obelisk"
    "\u2021": "doppelkreuz",                     # [‡] — commentaire : "double dagger"
    "\u00a9": "copyrightzeichen",                # [©]
    "\u00ae": "registered-zeichen",              # [®] — commentaire : "eingetragenes warenzeichen"
    "\u2122": "trademark-zeichen",               # [™] — commentaire : gleiche funktion wie ®
    "\u00d7": "multiplikationszeichen",          # [×]
    "\u00f7": "divisionszeichen",                # [÷]
    "\u2260": "ungleich",                        # [≠]
    "\u2264": "kleiner-gleich",                  # [≤]
    "\u2265": "grösser-gleich",                  # [≥]

    # ==================================================================
    # 10. LEERZEICHEN (nur kategorie Zs)
    # Alle breiten teilen den wert "leerzeichen" oder "zwischenraum".
    # ==================================================================
    "\u0020": "Leerzeichen",                     # [ ] — commentaire : normales Leerzeichen
    "\u00a0": "leerzeichen",                     # [ ] — commentaire : geschütztes leerzeichen
    "\u202f": "leerzeichen",                     # [ ] — commentaire : schmales geschütztes leerzeichen
    "\u2009": "leerzeichen",                     # [ ] — commentaire : dünnes leerzeichen
    "\u2007": "leerzeichen",                     # [ ] — commentaire : zahlenleerzeichen
    "\u2008": "leerzeichen",                     # [ ] — commentaire : punktierungsleerzeichen
    "\u200a": "leerzeichen",                     # [ ] — commentaire : haarleerzeichen

    # ==================================================================
    # 11. SPEZIELL: kategorien Zp, Zl und C (steuerung und format)
    # Zp = absatztrennzeichen, Zl = zeilentrennzeichen,
    # C  = steuerung (Cc), format (Cf), privater bereich (Co), nicht zugewiesen (Cn).
    # ==================================================================
    # --- Zp und Zl ---
    "\u2029": "leerzeichen",                     # [ ] — commentaire : absatztrennzeichen, als leerzeichen gelesen
    "\u2028": "leerzeichen",                     # [ ] — commentaire : zeilentrennzeichen, als leerzeichen gelesen

    # --- Cc: steuerzeichen ---
    "\u0009": "leerzeichen",                     # [ ] — commentaire : tabulator, als leerzeichen gelesen
    "\u000a": "leerzeichen",                     # [ ] — commentaire : zeilenvorschub (LF), als leerzeichen gelesen
    "\u000b": "leerzeichen",                     # [ ] — commentaire : vertikaler tabulator
    "\u000c": "leerzeichen",                     # [ ] — commentaire : seitenvorschub (FF)
    "\u000d": "leerzeichen",                     # [ ] — commentaire : wagenrücklauf (CR)
    "\u0000": "",                                # [ ] — commentaire : NUL, ignoriert
    "\u0001": "",                                # [ ] — commentaire : SOH, ignoriert
    "\u0002": "",                                # [ ] — commentaire : STX, ignoriert
    "\u0003": "",                                # [ ] — commentaire : ETX, ignoriert
    "\u0004": "",                                # [ ] — commentaire : EOT, ignoriert
    "\u0005": "",                                # [ ] — commentaire : ENQ, ignoriert
    "\u0006": "",                                # [ ] — commentaire : ACK, ignoriert
    "\u0007": "",                                # [ ] — commentaire : BEL, ignoriert
    "\u0008": "",                                # [ ] — commentaire : rückschritt (BS), ignoriert
    "\u000e": "",                                # [ ] — commentaire : Shift In, ignoriert
    "\u000f": "",                                # [ ] — commentaire : Shift Out, ignoriert
    "\u0010": "",                                # [ ] — commentaire : DLE, ignoriert
    "\u0011": "",                                # [ ] — commentaire : DC1, ignoriert
    "\u0012": "",                                # [ ] — commentaire : DC2, ignoriert
    "\u0013": "",                                # [ ] — commentaire : DC3, ignoriert
    "\u0014": "",                                # [ ] — commentaire : DC4, ignoriert
    "\u0015": "",                                # [ ] — commentaire : NAK, ignoriert
    "\u0016": "",                                # [ ] — commentaire : SYN, ignoriert
    "\u0017": "",                                # [ ] — commentaire : ETB, ignoriert
    "\u0018": "",                                # [ ] — commentaire : CAN, ignoriert
    "\u0019": "",                                # [ ] — commentaire : EM, ignoriert
    "\u001a": "",                                # [ ] — commentaire : SUB, ignoriert
    "\u001b": "",                                # [ ] — commentaire : Escape, ignoriert
    "\u001c": "",                                # [ ] — commentaire : dateitrennzeichen, ignoriert
    "\u001d": "",                                # [ ] — commentaire : gruppentrennzeichen, ignoriert
    "\u001e": "",                                # [ ] — commentaire : datensatztrennzeichen, ignoriert
    "\u001f": "",                                # [ ] — commentaire : einheitentrennzeichen, ignoriert
    "\u007f": "",                                # [ ] — commentaire : DEL, ignoriert

    # --- Cf: formatzeichen (unsichtbar) ---
    "\u00ad": "",                                # [­] — commentaire : bedingter trennstrich (SOFT HYPHEN), ignoriert
    "\u200b": "",                                # [​] — commentaire : nullbreitenleerzeichen, ignoriert
    "\u200c": "",                                # [‌] — commentaire : ZWNJ, ignoriert
    "\u200d": "",                                # [‍] — commentaire : ZWJ, ignoriert
    "\u200e": "",                                # [‎] — commentaire : LRM, ignoriert
    "\u200f": "",                                # [‏] — commentaire : RLM, ignoriert
    "\u202a": "",                                # [‎] — commentaire : LRE, ignoriert
    "\u202b": "",                                # [‏] — commentaire : RLE, ignoriert
    "\u202c": "",                                # [‬] — commentaire : PDF, ignoriert
    "\u202d": "",                                # [‎] — commentaire : LRO, ignoriert
    "\u202e": "",                                # [‏] — commentaire : RLO, ignoriert
    "\u2060": "",                                # [⁠] — commentaire : wortverbinder (WJ), ignoriert
    "\ufeff": "",                                # [﻿] — commentaire : BOM, ignoriert

    # --- Co und Cn: nicht aufzählbar, mit fallback behandeln ---
    # Die bereiche Co (U+E000–U+F8FF) und Cn (nicht zugewiesen) haben keine
    # aussprache: im TTS-code mit leerer zeichenkette als fallback behandeln.
}



r"""
  _____ _        _ _
 |_   _| |_ __ _| | | ___
   | | | __/ _` | | |/ _ \
   | | | || (_| | | |  __/
   |_|  \__\__,_|_|_|\___|
"""

epel_tts_it = {
    # ==================================================================
    # 1. LETTERE ACCENTATE
    # L'italiano usa l'accento grave e acuto su vocali aperte e chiuse.
    # ==================================================================
    "\u00e0": "a con accento grave",             # [à]
    "\u00c0": "a maiuscola con accento grave",   # [À]
    "\u00e8": "e con accento grave",             # [è]
    "\u00c8": "e maiuscola con accento grave",   # [È]
    "\u00e9": "e con accento acuto",             # [é]
    "\u00c9": "e maiuscola con accento acuto",   # [É]
    "\u00ec": "i con accento grave",             # [ì]
    "\u00cc": "i maiuscola con accento grave",   # [Ì]
    "\u00f2": "o con accento grave",             # [ò]
    "\u00d2": "o maiuscola con accento grave",   # [Ò]
    "\u00f9": "u con accento grave",             # [ù]
    "\u00d9": "u maiuscola con accento grave",   # [Ù]

    # ==================================================================
    # 2. LETTERE PARTICOLARI
    # Nessuna lettera speciale propria dell'italiano standard.
    # ==================================================================

    # ==================================================================
    # 3. LETTERE MAIUSCOLE
    # ==================================================================
    "\u0041": "a maiuscola",                     # [A]
    "\u0042": "b maiuscola",                     # [B]
    "\u0043": "c maiuscola",                     # [C]
    "\u0044": "d maiuscola",                     # [D]
    "\u0045": "e maiuscola",                     # [E]
    "\u0046": "f maiuscola",                     # [F]
    "\u0047": "g maiuscola",                     # [G]
    "\u0048": "h maiuscola",                     # [H]
    "\u0049": "i maiuscola",                     # [I]
    "\u004a": "i lunga maiuscola",               # [J] — commentaire : in italiano "i lunga"
    "\u004b": "cappa maiuscola",                 # [K] — commentaire : in italiano "cappa"
    "\u004c": "l maiuscola",                     # [L]
    "\u004d": "m maiuscola",                     # [M]
    "\u004e": "n maiuscola",                     # [N]
    "\u004f": "o maiuscola",                     # [O]
    "\u0050": "p maiuscola",                     # [P]
    "\u0051": "q maiuscola",                     # [Q]
    "\u0052": "r maiuscola",                     # [R]
    "\u0053": "s maiuscola",                     # [S]
    "\u0054": "t maiuscola",                     # [T]
    "\u0055": "u maiuscola",                     # [U]
    "\u0056": "v maiuscola",                     # [V]
    "\u0057": "doppia v maiuscola",              # [W] — commentaire : "doppia vu"
    "\u0058": "x maiuscola",                     # [X] — commentaire : "ics"
    "\u0059": "ipsilon maiuscola",               # [Y] — commentaire : "i greca" o "ipsilon"
    "\u005a": "z maiuscola",                     # [Z] — commentaire : "zeta"

    # ==================================================================
    # 4. LETTERE MINUSCOLE
    # ==================================================================
    "\u0061": "a",                               # [a]
    "\u0062": "b",                               # [b]
    "\u0063": "c",                               # [c]
    "\u0064": "d",                               # [d]
    "\u0065": "e",                               # [e]
    "\u0066": "f",                               # [f]
    "\u0067": "g",                               # [g]
    "\u0068": "h",                               # [h]
    "\u0069": "i",                               # [i]
    "\u006a": "i lunga",                         # [j] — commentaire : in italiano "i lunga"
    "\u006b": "cappa",                           # [k] — commentaire : in italiano "cappa"
    "\u006c": "l",                               # [l]
    "\u006d": "m",                               # [m]
    "\u006e": "n",                               # [n]
    "\u006f": "o",                               # [o]
    "\u0070": "p",                               # [p]
    "\u0071": "q",                               # [q]
    "\u0072": "r",                               # [r]
    "\u0073": "s",                               # [s]
    "\u0074": "t",                               # [t]
    "\u0075": "u",                               # [u]
    "\u0076": "v",                               # [v]
    "\u0077": "doppia v",                        # [w] — commentaire : "doppia vu"
    "\u0078": "x",                               # [x] — commentaire : "ics"
    "\u0079": "ipsilon",                         # [y] — commentaire : "i greca" o "ipsilon"
    "\u007a": "z",                               # [z] — commentaire : "zeta"

    # ==================================================================
    # 5. PUNTEGGIATURA
    # L'italiano non usa segni di apertura invertiti: ? e ! aprono direttamente.
    # ==================================================================
    "\u002c": "virgola",                         # [,]
    "\u002e": "punto",                           # [.]
    "\u003b": "punto e virgola",                  # [;]
    "\u003a": "due punti",                        # [:]
    "\u003f": "punto interrogativo",              # [?]
    "\u0021": "punto esclamativo",               # [!]
    "\u2026": "puntini di sospensione",          # […] — commentaire : anche "puntini"
    "\u0028": "parentesi aperta",                # [(]
    "\u0029": "parentesi chiusa",                # [)]
    "\u005b": "parentesi quadra aperta",         # [[]
    "\u005d": "parentesi quadra chiusa",         # []]
    "\u007b": "graffa aperta",                   # [{]
    "\u007d": "graffa chiusa",                   # [}]
    "\u00b7": "punto medio",                     # [·]
    "\u2030": "per mille",                       # [‰]
    "\u00a4": "simbolo monetario",               # [¤]

    # ==================================================================
    # 6. APOSTROFI
    # L'apostrofo è essenziale in italiano (elisioni, troncamenti).
    # Tutti e tre i tipi condividono il valore "apostrofo".
    # ==================================================================
    "\u0027": "apostrofo",                       # ['] dritto (tastiera)
    "\u2019": "apostrofo",                       # [’] tipografico — commentaire : stesso valore
    "\u02bc": "apostrofo",                       # [ʼ] apostrofo lettera — commentaire : stesso valore
    "\u0060": "apostrofo",                       # [`] accento grave — commentaire : stesso valore

    # ==================================================================
    # 7. VIRGOLETTE (distinzione apertura / chiusura)
    # Le virgolette basse « » sono lo standard italiano; le alte “ ” sono comuni.
    # ==================================================================
    "\u00ab": "apri virgolette",                 # [«] virgolette basse — commentaire : standard italiano
    "\u00bb": "chiudi virgolette",               # [»]
    "\u201e": "apri virgolette",                 # [„] virgolette tedesche — commentaire : usate in italiano, stesso valore
    "\u201c": "apri virgolette",                 # [“] virgolette alte
    "\u201d": "chiudi virgolette",               # [”]
    "\u201f": "chiudi virgolette",               # [‟] — commentaire : rara
    "\u0022": "virgolette",                      # ["] dritte — commentaire : apertura o chiusura a seconda del contesto
    "\u2018": "apri virgolette",                 # [‘] virgolette singole basse
    # "\u2019": "chiudi virgolette",               # [’] — précision : stesso codice dell'apostrofo; chiude anche le virgolette singole
    "\u201b": "chiudi virgolette",               # [‛] — commentaire : rara
    "\u201a": "virgola",                         # [‚] virgola singola bassa
    "\u2039": "apri virgolette",                 # [‹] virgolette singole basse — commentaire : rara
    "\u203a": "chiudi virgolette",               # [›]

    # ==================================================================
    # 8. TRATTINI E BARRE
    # Il trattino (hyphen-minus) è polivalente: valore "trattino" (uso dominante).
    # Semicomma, virgola e puntini di elenco condividono il valore "trattino lungo".
    # ==================================================================
    "\u002d": "trattino",                        # [-] trattino (tastiera) — commentaire : uso dominante
    "\u2010": "trattino",                        # [‐] trattino vero — commentaire : stesso valore
    "\u2011": "trattino",                        # [‑] trattino non separabile — commentaire : stesso valore
    "\ufe63": "trattino",                        # [﹣] variante piccola — commentaire : stesso valore
    "\uff0d": "trattino",                        # [－] a larghezza piena — commentaire : stesso valore
    "\u2012": "trattino lungo",                  # [‒] trattino numerico
    "\u2013": "trattino lungo",                  # [–] semivirgola (en dash)
    "\u2014": "trattino lungo",                  # [—] virgola (em dash)
    "\u2015": "trattino lungo",                  # [―] barra orizzontale
    "\u2212": "meno",                            # [−] segno meno matematico
    "\u2022": "trattino lungo",                  # [•] puntino elenco — commentaire : letto come trattino di elenco
    "\u2023": "trattino lungo",                  # [‣] puntino triangolare — commentaire : idem
    "\u002f": "barra",                           # [/] — commentaire : "barra" o "slash"
    "\u005c": "barra inversa",                   # [\]
    "\u007c": "barra verticale",                 # [|] — commentaire : anche "pipe"
    "\u005f": "trattino basso",                  # [_] — commentaire : "underscore"

    # ==================================================================
    # 9. SIMBOLI E SEGNI
    # ==================================================================
    "\u20ac": "euro",                            # [€]
    "\u0024": "dollaro",                         # [$]
    "\u00a3": "sterlina",                        # [£]
    "\u00a2": "cent",                            # [¢]
    "\u0023": "cancelletto",                     # [#] — commentaire : "cancelletto" o "diesis"
    "\u002a": "asterisco",                       # [*]
    "\u0040": "chiocciola",                      # [@] — commentaire : "chiocciola"
    "\u0026": "e commerciale",                   # [&] — commentaire : "e commerciale" o "ampersand"
    "\u0025": "percento",                        # [%]
    "\u002b": "più",                             # [+]
    "\u003d": "uguale",                           # [=]
    "\u003c": "minore",                           # [<]
    "\u003e": "maggiore",                         # [>]
    "\u005e": "accento circonflesso",            # [^]
    "\u007e": "tilde",                           # [~]
    "\u00b0": "grado",                           # [°]
    "\u00a7": "paragrafo",                       # [§]
    "\u00b6": "paragrafo",                       # [¶] — commentaire : "pilcrow", stesso valore di §
    "\u2020": "croce",                           # [†] — commentaire : "daga" o "obelisco"
    "\u2021": "doppia croce",                    # [‡]
    "\u00a9": "copyright",                       # [©]
    "\u00ae": "marchio registrato",              # [®]
    "\u2122": "marchio registrato",              # [™] — commentaire : stesso valore di ®
    "\u00d7": "moltiplicato per",                # [×]
    "\u00f7": "diviso per",                      # [÷]
    "\u2260": "diverso da",                      # [≠]
    "\u2264": "minore o uguale",                 # [≤]
    "\u2265": "maggiore o uguale",               # [≥]

    # ==================================================================
    # 10. SPAZI (solo categoria Zs)
    # Tutte le larghezze condividono il valore "spazio".
    # ==================================================================
    "\u0020": "spazio",                          # [ ] spazio normale
    "\u00a0": "spazio",                          # [ ] spazio non separabile — commentaire : stesso valore
    "\u202f": "spazio",                          # [ ] spazio stretto non separabile — commentaire : stesso valore
    "\u2009": "spazio",                          # [ ] spazio sottile — commentaire : stesso valore
    "\u2007": "spazio",                          # [ ] spazio numerico — commentaire : stesso valore
    "\u2008": "spazio",                          # [ ] spazio di punteggiatura — commentaire : stesso valore
    "\u200a": "spazio",                          # [ ] spazio sottile — commentaire : stesso valore

    # ==================================================================
    # 11. SPECIALE: categorie Zp, Zl e C (controllo e formato)
    # Zp = separatore di paragrafo, Zl = separatore di riga,
    # C  = controllo (Cc), formato (Cf), uso privato (Co), non assegnato (Cn).
    # ==================================================================
    # --- Zp e Zl ---
    "\u2029": "spazio",                          # [ ] separatore di paragrafo — commentaire : letto come spazio
    "\u2028": "spazio",                          # [ ] separatore di riga — commentaire : letto come spazio

    # --- Cc: caratteri di controllo ---
    "\u0009": "spazio",                          # [ ] tabulazione — commentaire : letto come spazio
    "\u000a": "spazio",                          # [ ] avanzamento riga (LF) — commentaire : letto come spazio
    "\u000b": "spazio",                          # [ ] tabulazione verticale — commentaire : idem
    "\u000c": "spazio",                          # [ ] avanzamento pagina (FF) — commentaire : idem
    "\u000d": "spazio",                          # [ ] ritorno a capo (CR) — commentaire : idem
    "\u0000": "",                                # [ ] NUL — commentaire : ignoré
    "\u0001": "",                                # [ ] SOH — commentaire : ignoré
    "\u0002": "",                                # [ ] STX — commentaire : ignoré
    "\u0003": "",                                # [ ] ETX — commentaire : ignoré
    "\u0004": "",                                # [ ] EOT — commentaire : ignoré
    "\u0005": "",                                # [ ] ENQ — commentaire : ignoré
    "\u0006": "",                                # [ ] ACK — commentaire : ignoré
    "\u0007": "",                                # [ ] BEL — commentaire : ignoré
    "\u0008": "",                                # [ ] retour arrière (BS) — commentaire : ignoré
    "\u000e": "",                                # [ ] Shift In — commentaire : ignoré
    "\u000f": "",                                # [ ] Shift Out — commentaire : ignoré
    "\u0010": "",                                # [ ] DLE — commentaire : ignoré
    "\u0011": "",                                # [ ] DC1 — commentaire : ignoré
    "\u0012": "",                                # [ ] DC2 — commentaire : ignoré
    "\u0013": "",                                # [ ] DC3 — commentaire : ignoré
    "\u0014": "",                                # [ ] DC4 — commentaire : ignoré
    "\u0015": "",                                # [ ] NAK — commentaire : ignoré
    "\u0016": "",                                # [ ] SYN — commentaire : ignoré
    "\u0017": "",                                # [ ] ETB — commentaire : ignoré
    "\u0018": "",                                # [ ] CAN — commentaire : ignoré
    "\u0019": "",                                # [ ] EM — commentaire : ignoré
    "\u001a": "",                                # [ ] SUB — commentaire : ignoré
    "\u001b": "",                                # [ ] Escape — commentaire : ignoré
    "\u001c": "",                                # [ ] séparateur de fichier — commentaire : ignoré
    "\u001d": "",                                # [ ] séparateur de groupe — commentaire : ignoré
    "\u001e": "",                                # [ ] séparateur d’enregistrement — commentaire : ignoré
    "\u001f": "",                                # [ ] séparateur d’unité — commentaire : ignoré
    "\u007f": "",                                # [ ] DEL — commentaire : ignoré

    # --- Cf: caratteri di formato (invisibili) ---
    "\u00ad": "",                                # [­] trattino condizionale (SOFT HYPHEN) — commentaire : ignoré
    "\u200b": "",                                # [​] spazio a larghezza zero — commentaire : ignoré
    "\u200c": "",                                # [‌] ZWNJ — commentaire : ignoré
    "\u200d": "",                                # [‍] ZWJ — commentaire : ignoré
    "\u200e": "",                                # [‎] LRM — commentaire : ignoré
    "\u200f": "",                                # [‏] RLM — commentaire : ignoré
    "\u202a": "",                                # [‎] LRE — commentaire : ignoré
    "\u202b": "",                                # [‏] RLE — commentaire : ignoré
    "\u202c": "",                                # [‬] PDF — commentaire : ignoré
    "\u202d": "",                                # [‎] LRO — commentaire : ignoré
    "\u202e": "",                                # [‏] RLO — commentaire : ignoré
    "\u2060": "",                                # [⁠] unione parole (WJ) — commentaire : ignoré
    "\ufeff": "",                                # [﻿] BOM — commentaire : ignoré

    # --- Co e Cn: non enumerabili, gestire con fallback ---
    # Gli intervalli Co (U+E000–U+F8FF) e Cn (non assegnati) non hanno
    # pronuncia possibile: da trattare di default con stringa vuota
    # nel codice del TTS (fallback), senza enumerazione esaustiva qui.
}


