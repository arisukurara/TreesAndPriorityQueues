from stack import Stack

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BinaryExpressionTree:
    def __init__(self):
        self.root = None
    
    def is_empty(self):
        if self.root is None:
            return True
        else:
            return False
    
    def clear_tree(self):
        self.root = None
    
    def build_from_postfix(self, postfix):
        tokens = postfix.split()
        stack = Stack()
        operators = ['+', '-', '*', '/']
        
        for token in tokens:
            if token in operators:
                if stack.is_empty():
                    raise ValueError("Invalid expression: not enough operands")
                
                new_node = TreeNode(token)
                
                if not stack.is_empty():
                    new_node.right = stack.pop()
                else:
                    raise ValueError("Invalid expression: not enough operands")
                
                if not stack.is_empty():
                    new_node.left = stack.pop()
                else:
                    raise ValueError("Invalid expression: not enough operands")
                
                stack.push(new_node)
            else:
                try:
                    float(token)
                    new_node = TreeNode(token)
                    stack.push(new_node)
                except ValueError:
                    raise ValueError(f"Invalid token: {token}")
        
        if stack.is_empty():
            raise ValueError("Invalid expression: no operands")
        
        self.root = stack.pop()
        
        if not stack.is_empty():
            raise ValueError("Invalid expression: unused tokens left")
    
    def evaluate_tree(self):
        if self.is_empty():
            raise ValueError("Tree is empty")
        return self._evaluate(self.root)
    
    def _evaluate(self, node):
        if node.left is None and node.right is None:
            return float(node.value)
        else:
            op = node.value
            x = self._evaluate(node.left)
            y = self._evaluate(node.right)
            
            if op == '+':
                return x + y
            elif op == '-':
                return x - y
            elif op == '*':
                return x * y
            elif op == '/':
                if y == 0:
                    raise ZeroDivisionError("Division by zero")
                return x / y
    
    def infix_traversal(self):
        if self.is_empty():
            raise ValueError("Tree is empty")
        out = []
        self._inorder(self.root, out)
        return ''.join(out)
    
    def _inorder(self, node, out):
        if node is not None:
            if node.left is not None and node.right is not None:
                out.append('(')
                self._inorder(node.left, out)
                out.append(' ')
                out.append(node.value)
                out.append(' ')
                self._inorder(node.right, out)
                out.append(')')
            else:
                out.append(node.value)
    
    def postfix_traversal(self):
        if self.is_empty():
            raise ValueError("Tree is empty")
        out = []
        self._postorder(self.root, out)
        return ' '.join(out)
    
    def _postorder(self, node, out):
        if node is not None:
            self._postorder(node.left, out)
            self._postorder(node.right, out)
            out.append(node.value)