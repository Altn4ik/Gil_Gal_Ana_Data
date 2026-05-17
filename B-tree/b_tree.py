class Node:
    def __init__(self, leaf=False):
        self.leaf = leaf
        self.keys = []
        self.children = []


class BTree:
    def __init__(self, t=3):
        self.t = t
        self.root = Node(leaf=True)
        self.steps = 0
        self.min_keys = t - 1

    def insert(self, key):
        self.steps = 0

        if len(self.root.keys) == 2 * self.t - 1:
            new_root = Node(leaf=False)
            new_root.children.append(self.root)
            self.root = new_root
            self._split_child(new_root, 0)
            self._insert_non_full(new_root, key)
        else:
            self._insert_non_full(self.root, key)

        return self.steps

    def _split_child(self, parent, i):
        t = self.t
        child = parent.children[i]
        new_child = Node(leaf=child.leaf)

        mid_key = child.keys[t - 1]

        new_child.keys = child.keys[t:]
        for _ in range(len(child.keys[t:])):
            self.steps += 1

        child.keys = child.keys[:t - 1]
        for _ in range(len(child.keys[:t - 1])):
            self.steps += 1

        if not child.leaf:
            new_child.children = child.children[t:]
            for _ in range(len(child.children[t:])):
                self.steps += 1

            child.children = child.children[:t]
            for _ in range(len(child.children[:t])):
                self.steps += 1

        parent.keys.insert(i, mid_key)
        parent.children.insert(i + 1, new_child)
        self.steps += 2

    def _insert_non_full(self, node, key):
        self.steps += 1
        i = len(node.keys) - 1

        if node.leaf:
            node.keys.append(0)
            while i >= 0 and key < node.keys[i]:
                node.keys[i + 1] = node.keys[i]
                i -= 1
                self.steps += 1
            node.keys[i + 1] = key
            self.steps += 1
        else:
            while i >= 0 and key < node.keys[i]:
                i -= 1
                self.steps += 1
            i += 1

            if len(node.children[i].keys) == 2 * self.t - 1:
                self._split_child(node, i)
                if key > node.keys[i]:
                    i += 1
                self.steps += 1

            self._insert_non_full(node.children[i], key)

    def search(self, key):
        self.steps = 0
        return self._search_node(self.root, key)

    def _search_node(self, node, key):
        if not node:
            return False

        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1
            self.steps += 1

        self.steps += 1

        if i < len(node.keys) and key == node.keys[i]:
            return True

        if node.leaf:
            return False

        return self._search_node(node.children[i], key)

    def delete(self, key):
        self.steps = 0

        if not self.root:
            return False

        result = self._delete_recursive(self.root, key)

        if len(self.root.keys) == 0 and not self.root.leaf:
            self.root = self.root.children[0]
            self.steps += 1

        return result

    def _delete_recursive(self, node, key):
        t = self.t
        i = 0

        while i < len(node.keys) and key > node.keys[i]:
            i += 1
            self.steps += 1

        self.steps += 1

        if i < len(node.keys) and key == node.keys[i]:
            if node.leaf:
                del node.keys[i]
                self.steps += 1
                return True
            else:
                left_child = node.children[i]
                right_child = node.children[i + 1]

                if len(left_child.keys) >= t:
                    pred = self._get_max(left_child)
                    node.keys[i] = pred
                    self.steps += 1
                    return self._delete_recursive(left_child, pred)
                elif len(right_child.keys) >= t:
                    succ = self._get_min(right_child)
                    node.keys[i] = succ
                    self.steps += 1
                    return self._delete_recursive(right_child, succ)
                else:
                    self._merge_nodes(node, i)
                    self.steps += 1
                    return self._delete_recursive(left_child, key)

        if node.leaf:
            return False

        child = node.children[i]

        if len(child.keys) < self.min_keys:
            if i > 0 and len(node.children[i - 1].keys) >= t:
                self._borrow_from_left(node, i)
                self.steps += 1
            elif i < len(node.children) - 1 and len(node.children[i + 1].keys) >= t:
                self._borrow_from_right(node, i)
                self.steps += 1
            else:
                if i > 0:
                    self._merge_nodes(node, i - 1)
                    self.steps += 1
                    child = node.children[i - 1]
                else:
                    self._merge_nodes(node, i)
                    self.steps += 1

        return self._delete_recursive(child, key)

    def _borrow_from_left(self, parent, i):
        child = parent.children[i]
        left_sibling = parent.children[i - 1]

        child.keys.insert(0, parent.keys[i - 1])
        self.steps += 1

        if not child.leaf:
            child.children.insert(0, left_sibling.children.pop())
            self.steps += 1

        parent.keys[i - 1] = left_sibling.keys.pop()
        self.steps += 1

    def _borrow_from_right(self, parent, i):
        child = parent.children[i]
        right_sibling = parent.children[i + 1]

        child.keys.append(parent.keys[i])
        self.steps += 1

        if not child.leaf:
            child.children.append(right_sibling.children.pop(0))
            self.steps += 1

        parent.keys[i] = right_sibling.keys.pop(0)
        self.steps += 1

    def _get_max(self, node):
        while not node.leaf:
            node = node.children[-1]
            self.steps += 1
        self.steps += 1
        return node.keys[-1]

    def _get_min(self, node):
        while not node.leaf:
            node = node.children[0]
            self.steps += 1
        self.steps += 1
        return node.keys[0]

    def _merge_nodes(self, parent, i):
        left = parent.children[i]
        right = parent.children[i + 1]

        left.keys.append(parent.keys[i])
        self.steps += 1

        for key in right.keys:
            left.keys.append(key)
            self.steps += 1

        if not left.leaf:
            for child in right.children:
                left.children.append(child)
                self.steps += 1

        del parent.keys[i]
        del parent.children[i + 1]
        self.steps += 2

    def get_height(self):
        height = 0
        current = self.root
        while not current.leaf and current.children:
            current = current.children[0]
            height += 1
        return height