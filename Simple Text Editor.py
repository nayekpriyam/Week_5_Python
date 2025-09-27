def simple_text_editor(operations):
    text = []
    history = []

    for op in operations:
        parts = op.split()
        if parts[0] == '1':
            history.append(text[:])
            text.extend(parts[1])
        elif parts[0] == '2':
            history.append(text[:])
            k = int(parts[1])
            text = text[:-k]
        elif parts[0] == '3':
            k = int(parts[1])
            print(text[k-1])
        elif parts[0] == '4':
            text = history.pop()

ops = ["1 abc", "3 3", "2 3", "1 xy", "3 2", "4", "4", "3 1"]
simple_text_editor(ops) 