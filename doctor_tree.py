class DoctorNode:
    pass # Delete this line and implement the DoctorNode class

    """
    Represents a doctor in the reporting structure.
    Each doctor can have a left and right subordinate.
    """
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None


class DoctorTree:
    pass # Delete this line and implement the DoctorTree class

    """
    Binary tree representing doctor reporting structure.
    Supports recursive insertion and tree traversals.
    """
    def __init__(self):
        self.root = None
    # INSERT 
    def insert(self, parent_name, new_name, side, current_node=None):
        if self.root is None:
            print("Tree is empty. Cannot insert without root. - doctor_tree.py:26")
            return False

        if side not in ("left", "right"):
            print("Invalid side. Use 'left' or 'right'. - doctor_tree.py:30")
            return False

        if current_node is None:
            current_node = self.root

        # Found parent
        if current_node.name == parent_name:
            if side == "left":
                if current_node.left is None:
                    current_node.left = DoctorNode(new_name)
                    return True
                else:
                    print(f"{parent_name} already has a left report. - doctor_tree.py:43")
                    return False
            else:
                if current_node.right is None:
                    current_node.right = DoctorNode(new_name)
                    return True
                else:
                    print(f"{parent_name} already has a right report. - doctor_tree.py:50")
                    return False

        # Search subtrees
        found_left = False
        found_right = False

        if current_node.left:
            found_left = self.insert(parent_name, new_name, side, current_node.left)

        if current_node.right and not found_left:
            found_right = self.insert(parent_name, new_name, side, current_node.right)

        if not (found_left or found_right) and current_node == self.root:
            print(f"Parent {parent_name} not found. - doctor_tree.py:64")
            return False

        return True

    # TRAVERSALS 
    def preorder(self, node):
        if node is None:
            return []
        result = [node.name]
        result += self.preorder(node.left)
        result += self.preorder(node.right)
        return result

    def inorder(self, node):
        if node is None:
            return []
        result = []
        result += self.inorder(node.left)
        result.append(node.name)
        result += self.inorder(node.right)
        return result

    def postorder(self, node):
        if node is None:
            return []
        result = []
        result += self.postorder(node.left)
        result += self.postorder(node.right)
        result.append(node.name)
        return result

# Test your DoctorTree and DoctorNode classes here

# TESTING 
if __name__ == "__main__":
    tree = DoctorTree()
    tree.root = DoctorNode("Dr. Croft")

    tree.insert("Dr. Croft", "Dr. Goldsmith", "right")
    tree.insert("Dr. Croft", "Dr. Phan", "left")
    tree.insert("Dr. Phan", "Dr. Carson", "right")
    tree.insert("Dr. Phan", "Dr. Morgan", "left")

    print("Preorder: - doctor_tree.py:108", tree.preorder(tree.root))
    print("Inorder: - doctor_tree.py:109", tree.inorder(tree.root))
    print("Postorder: - doctor_tree.py:110", tree.postorder(tree.root))

    # Edge cases
    tree.insert("Dr. Fake", "Dr. Test", "left")     # parent not found
    tree.insert("Dr. Croft", "Dr. Extra", "up")     # invalid side



