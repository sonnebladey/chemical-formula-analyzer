#yield pause function and give one by one
#gives pairs one by one insted of immediately


def element_generator(elements):

    for el, count in elements.items():
        yield el, count