def calculate_gc(sequence):
    g = sequence.count("G")
    c = sequence.count("C")
    return ((g + c) / len(sequence)) * 100


def calculate_at(sequence):
    a = sequence.count("A")
    t = sequence.count("T")
    return ((a + t) / len(sequence)) * 100
