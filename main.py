from binary_expression_tree import *

def run_demo(postfix):
    print("----- Binary Expression Tree -----\n")
    for pf in postfix:
        T = BinaryExpressionTree()
        T.build_from_postfix(pf)
        infix = T.infix_traversal()
        postfix = T.postfix_traversal()
        value = T.evaluate_tree()
        print(f"Infix Expression:   {infix}")
        print(f"Postfix Expression: {postfix}")
        print(f"Evaluated Result:   {value}\n")

if __name__ == "__main__":

    postfix = ["5 3 +",
               "8 2 - 3 +",
               "5 3 8 * +",
               "6 2 / 3 +",
               "5 8 + 3 -",
               "5 3 + 8 *",
               "8 2 3 * + 6 -",
               "5 3 8 * + 2 /",
               "8 2 + 3 6 * -",
               "5 3 + 8 2 / -"]

    run_demo(postfix)
