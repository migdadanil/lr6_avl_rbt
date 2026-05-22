class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:

    def get_height(self, node):
        if node is None:
            return 0
        return node.height

    def get_balance(self, node):
        if node is None:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def update_height(self, node):
        node.height = 1 + max(self.get_height(node.left), self.get_height(node.right))

    def rotate_right(self, y):
        x = y.left
        T2 = x.right

        x.right = y
        y.left = T2

        self.update_height(y)
        self.update_height(x)
        return x

    def rotate_left(self, x):
        y = x.right
        T2 = y.left

        y.left = x
        x.right = T2

        self.update_height(x)
        self.update_height(y)
        return y

    def balance(self, node):
        self.update_height(node)
        bf = self.get_balance(node)

        if bf > 1 and self.get_balance(node.left) >= 0:
            return self.rotate_right(node)

        if bf > 1 and self.get_balance(node.left) < 0:
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)

        if bf < -1 and self.get_balance(node.right) <= 0:
            return self.rotate_left(node)

        if bf < -1 and self.get_balance(node.right) > 0:
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        return node

    def insert(self, node, key):
        if not node:
            return Node(key)

        if key < node.key:
            node.left = self.insert(node.left, key)
        elif key > node.key:
            node.right = self.insert(node.right, key)
        else:
            return node

        return self.balance(node)

    def get_min_node(self, node):
        while node.left:
            node = node.left
        return node

    def delete(self, node, key):
        if not node:
            return node

        if key < node.key:
            node.left = self.delete(node.left, key)
        elif key > node.key:
            node.right = self.delete(node.right, key)
        else:
            if not node.left:
                return node.right
            elif not node.right:
                return node.left

            successor = self.get_min_node(node.right)
            node.key = successor.key
            node.right = self.delete(node.right, successor.key)

        return self.balance(node)

    def inorder(self, node, result=None):
        if result is None:
            result = []
        if node:
            self.inorder(node.left, result)
            result.append(node.key)
            self.inorder(node.right, result)
        return result


tree = AVLTree()
root = None

print("=== АВЛ-дерево ===")

for val in [10, 20, 30, 40, 50, 25]:
    root = tree.insert(root, val)
    print(f"Вставка {val}: {tree.inorder(root)}")

print(f"Высота дерева: {tree.get_height(root)}")
print(f"Баланс корня: {tree.get_balance(root)}")

print("Удаляем 40...")
root = tree.delete(root, 40)
print(f"После удаления: {tree.inorder(root)}")
print(f"Высота дерева: {tree.get_height(root)}")
