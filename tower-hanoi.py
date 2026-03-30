class Node:
    def __init__(self, index):
        self.index = index
        self.next = None
        self.prev = None

def hanoi_solver(n):
    rod = [[], [], []]

    # filling for n disks
    for i in range(n, 0, -1):
        rod[0].append(i)

    # indecies as doubly linked list
    rod0 = Node(0)
    rod1 = Node(1)
    rod2 = Node(2)
    rod0.next = rod1
    rod0.prev = rod2
    rod1.next = rod2
    rod1.prev = rod0
    rod2.next = rod0
    rod2.prev = rod1

    # startmove
    current = rod0
    current_odd = rod0

    return_string = f'{rod[0]} {rod[1]} {rod[2]}\n'

    for step in range(2 ** n - 1): 
        if (step + 1) % 2: 
            if n % 2: # n odd (-1)
                move = rod[current_odd.index].pop()
                current_odd = current_odd.prev
                current = current_odd
            else: # n even (+1)
                move = rod[current_odd.index].pop()
                current_odd = current_odd.next
                current = current_odd

        else: # one option in every even move
            if rod[current.prev.index] == []:
                move = rod[current.next.index].pop()
                current = current.prev
            elif rod[current.next.index] == []:
                move = rod[current.prev.index].pop()
                current = current.next
            elif rod[current.next.index][-1] < rod[current.prev.index][-1]:
                move = rod[current.next.index].pop()
                current = current.prev
            else:
                move = rod[current.prev.index].pop()
                current = current.next

        rod[current.index].append(move)
        return_string += f'{rod[0]} {rod[1]} {rod[2]}\n'
    
    return_string = return_string[:-1]    
    return return_string


print(hanoi_solver(1))
print(hanoi_solver(2))
print(hanoi_solver(3))
print(hanoi_solver(4))
print(hanoi_solver(5))

