def tree(label, branches=[]):
    for branch in branches:
        assert is_tree(branch), 'branches must be trees'
    return [label] + list(branches)

def label(tree):
    return tree[0]

def branches(tree):
    return tree[1:]

def is_leaf(tree):
    return not branches(tree)

def is_tree(tree):
    if type(tree) != list or len(tree) < 1:
        return False
    for branch in branches(tree):
        if not is_tree(branch):
            return False
    return True

def has_path(tree,p):
    if p == [label(tree)]:
        return True
    elif label(tree)!=p[0]:
        return False
    else:
        for b in branches(tree):
            if has_path(b,p[1:]):
                return True
        return False

def find_path(tree,x):
    if label(tree)==x:
        return [label(tree)]
    for b in branches(tree):
        path = find_path(b,x)
        if path:
            return [label[tree]]+path
    return None

