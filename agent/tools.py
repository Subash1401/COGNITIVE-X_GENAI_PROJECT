import ast
import operator
import math

def safe_calculate(expression):

    operations = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
        ast.USub: operator.neg
    }

    def calculate(node):

        if isinstance(node, ast.Expression):
            return calculate(node.body)

        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value

        elif isinstance(node, ast.BinOp):
            left = calculate(node.left)
            right = calculate(node.right)
            return operations[type(node.op)](left, right)

        elif isinstance(node, ast.UnaryOp):
            return operations[type(node.op)](calculate(node.operand))

        else:
            raise ValueError("Invalid expression")

    tree = ast.parse(expression, mode="eval")
    return calculate(tree)


def search_documents(query):
    from rag.hybrid_search import hybrid_search

    results = hybrid_search(query, top_k=5)
    return results