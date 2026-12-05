class TennisGame:
    LOVE = 0
    FIFTEEN = 1
    THIRTY = 2
    FORTY = 3

    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_score = self.player1_score + 1
        else:
            self.player2_score = self.player2_score + 1

    def get_equal_score(self):
        if self.player1_score == self.LOVE:
            return "Love-All"
        elif self.player1_score == self.FIFTEEN:
            return "Fifteen-All"
        elif self.player1_score == self.THIRTY:
            return "Thirty-All"
        else:
            return "Deuce"

    def get_advantage_score(self):
        score_difference = self.player1_score - self.player2_score

        if score_difference == 1:
            return "Advantage player1"
        elif score_difference == -1:
            return "Advantage player2"
        elif score_difference >= 2:
            return "Win for player1"
        else:
            return "Win for player2"

    def get_regular_score(self):
        score = ""
        for player_score in [self.player1_score, self.player2_score]:
            if score:
                score += "-"

            if player_score == self.LOVE:
                score += "Love"
            elif player_score == self.FIFTEEN:
                score += "Fifteen"
            elif player_score == self.THIRTY:
                score += "Thirty"
            elif player_score == self.FORTY:
                score += "Forty"

        return score


    def get_score(self):
        if self.player1_score == self.player2_score:
            return self.get_equal_score()

        if self.player1_score >= self.FORTY + 1 or self.player2_score >= self.FORTY + 1:
            return self.get_advantage_score()

        return self.get_regular_score()
