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
		return False
	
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
		return False
	
	def move(self, direction: str):
		if direction == 'up':
			self.transpose()
			self.move_left()
			self.transpose()
			self.add_random_tile()
		elif direction == 'down':
			self.transpose()
			self.flip_horizontal()
			self.move_left()
			self.flip_horizontal()
			self.transpose()
			self.add_random_tile()
		elif direction == 'left':
			self.move_left()
			self.add_random_tile()
		elif direction == 'right':
			self.flip_horizontal()
			self.move_left()
			self.flip_horizontal()
			self.add_random_tile()
		else:
			raise ValueError("Invalid move direction")
	
	def move_left(self):
		for i in range(self.size):
			win_start = 0
			win_end = 1
			while win_start < self.size and win_end < self.size:
				if win_start == win_end and win_end < self.size - 1:
					win_end += 1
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

if __name__ == "__main__":
	board = GameBoard()
	ui = ConsoleUI(board)

	while not board.lost:
		ui.display_board()
		move = ui.query_move()
		board.move(move)
		if board.lost:
			ui.display_loss()
			board.reset()