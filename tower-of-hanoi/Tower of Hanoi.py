# Tower of Hanoi
# Credit: Dr. Kenneth Wai-Ting Leung, Associate Professor of Engineering Education in the Department of Computer Science and Engineering at HKUST (Discrete Math for Computer Science - Algorithms & Recursion).
# Three pegs
# n: The total number of disks currently being moved.
#  The first peg has 𝑛 disks of different sizes
#  The other two legs are empty
# Rule: Move the disks one at a time from one peg to another as long as a larger disk is never placed on a smaller disk
# Goal: Move all disks to the second peg

# Step 1: Move the top 𝑛 − 1 disks from peg 1 to peg 3
#  This sub-problem is the same as the original problem, but on 𝑛 − 1 disks
# Step 2: Move the largest disk from peg 1 to peg 2
# Step 3: Move the 𝑛 − 1 disks from peg 3 to peg 2
# Also a sub-problem on 𝑛 − 1 disks

# from_rod: The origin peg where the stack of disks is initially located.
# to_rod: The final destination peg where the disks need to end up.
# aux_rod: The auxiliary (or spare) peg used to temporarily hold disks during the transfer process.

def tower_of_hanoi(n,aux_rod,to_rod,from_rod):
    if n == 0:
        return
    tower_of_hanoi(n-1,from_rod,aux_rod,to_rod)
    print("Move disk",n,"from rod", from_rod,"to rod",to_rod)
    tower_of_hanoi(n-1,aux_rod,to_rod,from_rod)

# Driver code
N = int(input("Enter number of disks: "))

# A, C, B are the name of rods
tower_of_hanoi(N,'A','C','B')
minimum_steps = 2**N - 1
print(f"Minimum moves: {minimum_steps}")