default soutien = 10
default credibilite = 10
default cohesion = 10

label start:
    scene sc01_bureau
    with dissolve

    "Tu es citoyen ordinaire, le regard rivé sur un dossier qui annonce la fermeture d'un atelier local et la perte d'autonomie de ta région."
    "Sur la table, une convocation de réunion publique côtoie tes notes de travail."

    menu:
        "Aller à la réunion locale pour écouter les habitants":
            $ soutien += 15
            $ cohesion += 10
            jump sc02_reunion

        "Vérifier d'abord les chiffres et préparer un dossier factuel":
            $ credibilite += 15
            $ soutien -= 5
            jump sc03_dossier

label sc02_reunion:
    scene sc02_reunion
    with dissolve

    "Dans une salle municipale bondée, les échanges sont tendus. Chacun guette ta parole pour savoir si tu défends vraiment l'intérêt général."

    menu:
        "Appeler à la mobilisation collective et à la souveraineté locale":
            $ soutien += 10
            $ cohesion += 15
            jump suite_acte1

        "Proposer un collectif citoyen structuré pour porter des revendications précises":
            $ credibilite += 10
            $ cohesion += 5
            jump suite_acte1

label sc03_dossier:
    scene sc03_dossier
    with dissolve

    "Les chiffres confirment ce que beaucoup redoutent : dépendance extérieure, décisions prises loin du terrain et perte de maîtrise sur l'avenir local."

    menu:
        "Publier une synthèse claire accessible à tous":
            $ soutien += 10
            $ credibilite += 5
            jump suite_acte1

        "Partager tes données d'abord avec des militants et élus locaux":
            $ credibilite += 10
            $ cohesion += 10
            jump suite_acte1

label suite_acte1:
    "Ta démarche vient de franchir un cap : tu n'es plus seulement spectateur, tu commences à peser sur le débat."
    "Fin de ce premier extrait prototype."
    return
