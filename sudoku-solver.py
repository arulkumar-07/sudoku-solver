import streamlit as st

# Create empty board
def create_board():
    return [[0]*9 for _ in range(9)]

# Check valid
def is_valid(board, row, col, num):
    if num in board[row]:
        return False

    for i in range(9):
        if board[i][col] == num:
            return False

    start_row, start_col = row - row % 3, col - col % 3

    for i in range(3):
        for j in range(3):
            if board[start_row+i][start_col+j] == num:
                return False

    return True

# Find empty
def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return i, j
    return None

# Solver
def solve(board):
    empty = find_empty(board)
    if not empty:
        return True

    row, col = empty

    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num

            if solve(board):
                return True

            board[row][col] = 0

    return False

# UI
st.title("🧩 Sudoku Solver")

board = []

st.write("Enter numbers (leave blank for empty cells):")

for i in range(9):
    row = []
    cols = st.columns(9)
    for j in range(9):
        val = cols[j].text_input(f"{i}-{j}", "", key=f"{i}-{j}")
        if val == "":
            row.append(0)
        else:
            row.append(int(val))
    board.append(row)

# Buttons
if st.button("Solve"):
    if solve(board):
        st.success("Solved Sudoku 🎉")
        st.write(board)
    else:
        st.error("No solution exists")

if st.button("Reset"):
    st.experimental_rerun()