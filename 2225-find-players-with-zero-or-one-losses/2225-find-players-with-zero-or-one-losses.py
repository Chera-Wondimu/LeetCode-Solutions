
class Solution:
    def findWinners(self, matches: List[List[int]]) -> List[List[int]]:
        losses = {}
        for winner, loser in matches:
            if winner not in losses:
                losses[winner] = 0
            losses[loser] = losses.get(loser, 0) + 1
        zero = []
        one = []
        for player, count in losses.items():
            if count == 0:
                zero.append(player)
            elif count == 1:
                one.append(player)
        zero.sort()
        one.sort()
        return [zero, one]
