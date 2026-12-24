
import hashlib
import re
import math


class Embedder:
    def __init__(self, dimensions=384):
        self.dimensions = dimensions

    def encode(self, texts):
        vectors = []

        for text in texts:
            vector = [0.0] * self.dimensions
            words = re.findall(r"\w+", text.lower())

            features = list(words)

            for word in words:
                padded = f"^{word}$"
                features.extend(
                    padded[i:i + 3]
                    for i in range(max(0, len(padded) - 2))
                )

            for feature in features:
                digest = hashlib.sha256(
                    feature.encode("utf-8")
                ).digest()

                index = int.from_bytes(digest[:4], "big") % self.dimensions
                sign = 1.0 if digest[4] % 2 == 0 else -1.0

                vector[index] += sign

            norm = math.sqrt(sum(x * x for x in vector))

            if norm:
                vector = [x / norm for x in vector]

            vectors.append(vector)

        return vectors
