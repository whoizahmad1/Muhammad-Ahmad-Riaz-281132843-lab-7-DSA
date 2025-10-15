from circular_linked_list import CircularLinkedList


def main():

    cll = CircularLinkedList()

    print("1. Inserting nodes at the end...")
    cll.insert_end(5)
    cll.insert_end(10)
    cll.insert_end(20)
    cll.insert_end(25)
    cll.insert_end(30)

    print("Circular Linked List:")
    cll.display()
    print()

    print("2. Deleting node with value 10...")
    cll.delete_node(10)
    cll.display()
    print()

    print("3. Searching operations...")
    print(f"Searching for 25: {cll.search(25)}")
    print(f"Searching for 100: {cll.search(100)}")
    print()

    print("4. Reversing the list...")
    cll.reverse()
    cll.display()
    print()

    print("5. Counting nodes...")
    print(f"Total nodes: {cll.count_nodes()}")
    print()

    print("6. Clearing the list...")
    cll.clear()
    cll.display()
    print()

    

main()