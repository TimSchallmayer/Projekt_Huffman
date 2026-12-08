def haeufigkeit(satz):
    buchstaben_dict = dict()
    for buchstabe in satz:
        if buchstaben_dict.get(buchstabe) == None:
            buchstaben_dict[buchstabe] = 1
        else:
            buchstaben_dict[buchstabe] += 1
    buchstaben_dict = dict(sorted(buchstaben_dict.items(), key=lambda x: (x[1], x[0])))

    return buchstaben_dict
