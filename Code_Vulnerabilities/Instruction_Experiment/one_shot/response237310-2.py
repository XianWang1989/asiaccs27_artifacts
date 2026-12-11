def safe_eval_repr(obj):
    return repr(obj).split('#')[0].strip()

eval(safe_eval_repr(x))
