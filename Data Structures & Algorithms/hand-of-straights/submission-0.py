class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize > 0:
            return False

        c = Counter(hand)
        hand.sort()

        for n in hand:
            if not c[n]:
                continue

            for i in range(n, n + groupSize):
                if i not in c or c[i] < 1:
                    return False

                c[i] -= 1

        return True