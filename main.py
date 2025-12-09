import random

class Board:
    def __init__(self, board):
        self.board = board

    def __str__(self):
        board_str = ''
        for row in self.board:
            row_str = [str(i) if i else '*' for i in row]
            board_str += ' '.join(row_str)
            board_str += '\n'
        return board_str

    def find_empty_cell(self):
        for row, contents in enumerate(self.board):
            try:
                col = contents.index(0)
                return row, col
            except ValueError:
                pass
        return None

    def valid_in_row(self, row, num):
        return num not in self.board[row]

    def valid_in_col(self, col, num):
        return all(self.board[row][col] != num for row in range(9))

    def valid_in_square(self, row, col, num):
        row_start = (row // 3) * 3
        col_start = (col // 3) * 3
        for row_no in range(row_start, row_start + 3):
            for col_no in range(col_start, col_start + 3):
                if self.board[row_no][col_no] == num:
                    return False
        return True

    def is_valid(self, empty, num):
        row, col = empty
        return (self.valid_in_row(row, num) and
                self.valid_in_col(col, num) and
                self.valid_in_square(row, col, num))

    def solver(self, shuffle=False):
        if (next_empty := self.find_empty_cell()) is None:
            return True

        guesses = list(range(1, 10))
        if shuffle:
            random.shuffle(guesses)

        for guess in guesses:
            if self.is_valid(next_empty, guess):
                row, col = next_empty
                self.board[row][col] = guess
                if self.solver(shuffle):
                    return True
                self.board[row][col] = 0
        return False

    def generate_puzzle(self, remove_count=40):
        self.board = [[0 for _ in range(9)] for _ in range(9)]
        self.solver(shuffle=True)
        attempts = remove_count
        while attempts > 0:
            row = random.randint(0, 8)
            col = random.randint(0, 8)
            if self.board[row][col] != 0:
                self.board[row][col] = 0
                attempts -= 1


if __name__ == "__main__":
    game = Board([[0] * 9 for _ in range(9)])
    game.generate_puzzle(remove_count=45)

    print("Generated Sudoku puzzle:")
    print(game)

    if game.solver():
        print("Solved Sudoku:")
        print(game)
    else:
        print("No solution found.")