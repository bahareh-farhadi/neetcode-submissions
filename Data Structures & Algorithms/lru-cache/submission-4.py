class Node:
    def __init__(self, key, value, left=None, right=None):
        self.key = key
        self.value = value
        self.left = left
        self.right = right
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.curr_size = 0
        self.node_dict = dict()
        self.head = Node(-1, -1)
        self.tail = Node(-1, -1)
        self.head.right = self.tail
        self.tail.left = self.head
        

    def get(self, key: int) -> int:
        if key not in self.node_dict:
            return -1
        node = self.node_dict[key]
        value = node.value
        prev_node = node.left
        next_node = node.right
        prev_node.right = next_node
        next_node.left = prev_node
        first_node = self.head.right
        node.right = first_node
        first_node.left = node
        node.left = self.head
        self.head.right = node
        return value
        

    def put(self, key: int, value: int) -> None:
        if key in self.node_dict:
            # just update the value
            node = self.node_dict[key]
            node.value = value
            prev_node = node.left
            next_node = node.right
            prev_node.right = next_node
            next_node.left = prev_node
            first_node = self.head.right
            node.right = first_node
            first_node.left = node
            node.left = self.head
            self.head.right = node
            return

        
        # create new node
        node = Node(key, value)
        self.node_dict[key] = node
        self.curr_size += 1
        if self.curr_size > self.capacity:
            # evict the last one
            last_node = self.tail.left
            deleted_key = last_node.key
            del self.node_dict[deleted_key]
            last_node_prev = last_node.left
            last_node_prev.right = self.tail
            self.tail.left = last_node_prev
            self.curr_size -= 1
        # add the new node at head
        first_node = self.head.right
        node.right = first_node
        first_node.left = node
        node.left = self.head
        self.head.right = node
        
        

        
