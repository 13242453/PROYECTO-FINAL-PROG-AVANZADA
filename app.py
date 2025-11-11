from flask import Flask, render_template, request, jsonify
from avl_tree import AVLTree

app = Flask(__name__)
tree = AVLTree()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/insert', methods=['POST'])
def insert():
    data = request.get_json()
    value = int(data.get('value'))
    tree.root = tree.insert(tree.root, value)
    response = {
        "inorder": tree.inorder(tree.root),
        "preorder": tree.preorder(tree.root),
        "postorder": tree.postorder(tree.root),
        "count": tree.nodeCount,
        "height": tree.get_height(tree.root),
        "balanced": abs(tree.get_balance(tree.root)) <= 1,
        "tree": tree.to_dict(tree.root)
    }
    return jsonify(response)

@app.route('/delete', methods=['POST'])
def delete():
    data = request.get_json()
    value = int(data.get('value'))
    tree.root = tree.delete(tree.root, value)
    response = {
        "inorder": tree.inorder(tree.root),
        "preorder": tree.preorder(tree.root),
        "postorder": tree.postorder(tree.root),
        "count": tree.nodeCount,
        "height": tree.get_height(tree.root),
        "balanced": abs(tree.get_balance(tree.root)) <= 1,
        "tree": tree.to_dict(tree.root)
    }
    return jsonify(response)

@app.route('/clear', methods=['POST'])
def clear():
    global tree
    tree = AVLTree()
    return jsonify({"status": "cleared"})

if __name__ == '__main__':
    app.run(debug=True)
