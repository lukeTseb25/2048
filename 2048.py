import tkinter as tk
import random
from abc import ABC, abstractmethod

class GameBoard:
	def __init__(self, size=4):
		self.size = size
		self.reset()
	
	def reset(self):
		self.board = [[0]*self.size for _ in range(self.size)]
		self.score = 0
		self.lost = False
		self.add_random_tile()
		self.add_random_tile()

	def add_random_tile(self):
		empty_cells = [(i, j) for i in range(self.size) for j in range(self.size) if self.board[i][j] == 0]
		if empty_cells:
			i, j = random.choice(empty_cells)
			self.board[i][j] = 2 if random.random() < 0.9 else 4

	def check_lost(self):
		if self.check_left_move_possible() or self.check_down_move_possible() or self.check_right_move_possible() or self.check_up_move_possible():
			return False
		self.lost = True
		return True
	
	def check_move_possible(self, direction: str):
		if direction == 'up':
			return self.check_up_move_possible()
		elif direction == 'down':
			return self.check_down_move_possible()
		elif direction == 'left':
			return self.check_left_move_possible()
		elif direction == 'right':
			return self.check_right_move_possible()
		else:
			raise ValueError("Invalid move direction")
	
	def check_up_move_possible(self):
		for j in range(self.size):
			win_start = 0
			win_end = 1
			while win_start < self.size and win_end < self.size:
				if self.board[win_end][j] == 0:
					win_end += 1
				elif self.board[win_start][j] == 0:
					return True
				elif self.board[win_start][j] == self.board[win_end][j] and self.board[win_start][j]:
					return True
				else:
					win_start += 1
				if win_start == win_end:
					win_end += 1
		return False
	
	def check_down_move_possible(self):
		for j in range(self.size):
			win_start = self.size - 1
			win_end = self.size - 2
			while win_start >= 0 and win_end >= 0:
				if self.board[win_end][j] == 0:
					win_end -= 1
				elif self.board[win_start][j] == 0:
					return True
				elif self.board[win_start][j] == self.board[win_end][j] and self.board[win_start][j]:
					return True
				else:
					win_start -= 1
				if win_start == win_end:
					win_end -= 1
		return False
	
	def check_left_move_possible(self):
		for i in range(self.size):
			win_start = 0
			win_end = 1
			while win_start < self.size and win_end < self.size:
				if self.board[i][win_end] == 0:
					win_end += 1
				elif self.board[i][win_start] == 0:
					return True
				elif self.board[i][win_start] == self.board[i][win_end] and self.board[i][win_start]:
					return True
				else:
					win_start += 1	
				if win_start == win_end:
					win_end += 1
		return False
	
	def check_right_move_possible(self):
		for i in range(self.size):
			win_start = self.size - 1
			win_end = self.size - 2
			while win_start >= 0 and win_end >= 0:
				if self.board[i][win_end] == 0:
					win_end -= 1
				elif self.board[i][win_start] == 0:
					return True
				elif self.board[i][win_start] == self.board[i][win_end] and self.board[i][win_start]:
					return True
				else:
					win_start -= 1
				if win_start == win_end:
					win_end -= 1
		return False
	
	def move(self, direction: str):
		if direction == 'up':
			self.move_up()
			self.add_random_tile()
		elif direction == 'down':
			self.move_down()
			self.add_random_tile()
		elif direction == 'left':
			self.move_left()
			self.add_random_tile()
		elif direction == 'right':
			self.move_right()
			self.add_random_tile()
		else:
			raise ValueError("Invalid move direction")
	
	def move_left(self):
		for i in range(self.size):
			win_start = 0
			win_end = 1
			while win_start < self.size and win_end < self.size:
				if self.board[i][win_end] == 0:
					win_end += 1
				elif self.board[i][win_start] == 0:
					self.board[i][win_start] = self.board[i][win_end]
					self.board[i][win_end] = 0
					win_end += 1
				elif self.board[i][win_start] == self.board[i][win_end] and self.board[i][win_start]:
					self.board[i][win_start] *= 2
					self.score += self.board[i][win_start]
					self.board[i][win_end] = 0
					win_start += 1
					win_end += 1
				else:
					win_start += 1	
				if win_start == win_end:
					win_end += 1
	
	def move_right(self):
		for i in range(self.size):
			win_start = self.size - 1
			win_end = self.size - 2
			while win_start >= 0 and win_end >= 0:
				if self.board[i][win_end] == 0:
					win_end -= 1
				elif self.board[i][win_start] == 0:
					self.board[i][win_start] = self.board[i][win_end]
					self.board[i][win_end] = 0
					win_end -= 1
				elif self.board[i][win_start] == self.board[i][win_end] and self.board[i][win_start]:
					self.board[i][win_start] *= 2
					self.score += self.board[i][win_start]
					self.board[i][win_end] = 0
					win_start -= 1
					win_end -= 1
				else:
					win_start -= 1
				if win_start == win_end:
					win_end -= 1

	def move_up(self):
		for j in range(self.size):
			win_start = 0
			win_end = 1
			while win_start < self.size and win_end < self.size:
				if self.board[win_end][j] == 0:
					win_end += 1
				elif self.board[win_start][j] == 0:
					self.board[win_start][j] = self.board[win_end][j]
					self.board[win_end][j] = 0
					win_end += 1
				elif self.board[win_start][j] == self.board[win_end][j] and self.board[win_start][j]:
					self.board[win_start][j] *= 2
					self.score += self.board[win_start][j]
					self.board[win_end][j] = 0
					win_start += 1
					win_end += 1
				else:
					win_start += 1	
				if win_start == win_end:
					win_end += 1

	def move_down(self):
		for j in range(self.size):
			win_start = self.size - 1
			win_end = self.size - 2
			while win_start >= 0 and win_end >= 0:
				if self.board[win_end][j] == 0:
					win_end -= 1
				elif self.board[win_start][j] == 0:
					self.board[win_start][j] = self.board[win_end][j]
					self.board[win_end][j] = 0
					win_end -= 1
				elif self.board[win_start][j] == self.board[win_end][j] and self.board[win_start][j]:
					self.board[win_start][j] *= 2
					self.score += self.board[win_start][j]
					self.board[win_end][j] = 0
					win_start -= 1
					win_end -= 1
				else:
					win_start -= 1	
				if win_start == win_end:
					win_end -= 1
	
	def transpose(self):
		self.board = [list(row) for row in zip(*self.board)]
	
	def flip_horizontal(self):
		for i in range(self.size):
			self.board[i].reverse()

class GameUI(ABC):
	@abstractmethod
	def __init__(self, board: GameBoard):
		self.board = board
	
	@abstractmethod
	def display_board(self):
		pass

	@abstractmethod
	def query_move(self):
		pass

class ConsoleUI(GameUI):
	def __init__(self, board: GameBoard):
		super().__init__(board)

	def display_board(self):
		print(f"Score: {self.board.score}")
		for row in self.board.board:
			print("\t".join(str(num) for num in row))
	
	def query_move(self):
		while (move := input("Enter move (up/down/left/right): ").lower()) and move not in ['up', 'down', 'left', 'right'] or self.board.check_move_possible(move) == False:
			print("Invalid move.")
		return move
	
	def display_loss(self):
		print("Game Over! No valid moves available.")

class TkinterUI(GameUI):
	def __init__(self, board: GameBoard):
		super().__init__(board)
		self.root = tk.Tk()
		self.root.title("2048 Game")
		self.cells = [[tk.Label(self.root, text="", width=4, height=2, font=("Helvetica", 24), borderwidth=2, relief="groove") for _ in range(board.size)] for _ in range(board.size)]
		for i in range(board.size):
			for j in range(board.size):
				self.cells[i][j].grid(row=i, column=j)
		self.root.bind("<Up>", lambda event: self.query_move('up'))
		self.root.bind("<Down>", lambda event: self.query_move('down'))
		self.root.bind("<Left>", lambda event: self.query_move('left'))
		self.root.bind("<Right>", lambda event: self.query_move('right'))
		self.display_board()
		self.root.mainloop()

	def display_board(self):
		for i in range(self.board.size):
			for j in range(self.board.size):
				value = self.board.board[i][j]
				self.cells[i][j].config(text=str(value) if value != 0 else "")
	
	def query_move(self, direction):
		if self.board.check_move_possible(direction):
			self.board.move(direction)
			self.display_board()
			if self.board.check_lost():
				self.display_loss()
	
	def display_loss(self):
		loss_label = tk.Label(self.root, text="Game Over!", font=("Helvetica", 32), fg="red")
		loss_label.grid(row=self.board.size//2, column=0, columnspan=self.board.size)

if __name__ == "__main__":
	board = GameBoard(size=8)
	ui = TkinterUI(board)
	# ui = ConsoleUI(board)

	while not board.lost:
		ui.display_board()
		move = ui.query_move()
		board.move(move)
		if board.lost:
			ui.display_loss()
			board.reset()