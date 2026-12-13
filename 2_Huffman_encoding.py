import heapq

def huffman(characters, frequency):
    heap = []

    for i in range(len(characters)):
        heapq.heappush(heap, (frequency[i], i, characters[i]))

    count = len(characters)

    while len(heap) > 1:
        f1, _, left = heapq.heappop(heap)
        f2, _, right = heapq.heappop(heap)

        heapq.heappush(heap, (f1 + f2, count , (left, right)))
        count += 1

    codes = {}

    def generate(node, code=""):
        if isinstance(node, str):
            codes[node] = code or "0"
        else:
            generate(node[0], code + "0")
            generate(node[1], code + "1")

    generate(heap[0][2])

    print("Character   Frequency   Code")

    for char, freq in zip(characters, frequency):
        print(char, "          ", freq, "       ", codes[char])


characters = ['A', 'B', 'C', 'D', 'E', 'F']
frequencies = [5, 9, 12, 13, 16, 45]

huffman(characters, frequencies)
